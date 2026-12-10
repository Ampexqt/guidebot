#!/usr/bin/env python3
"""Presentation demo: continuous alternating feet stepping while blocked + 100% max speaker.

Behavior:
- While an object/wall is in front of the HC-SR04 ultrasonic sensor (< 35 cm):
  * Feet servos (Channel 3 = Left foot, Channel 2 = Right foot) continuously alternate
    full-stroke steps (2000 us <-> 1000 us, one foot at a time so peak current stays low
    and 180-degree servos keep visibly stepping without ever parking in place).
  * USB speaker speaks "There is something blocking the way." at 100% max volume
    (ALSA 100% unmuted + eSpeak amplitude 200), repeating every cooldown while blocked.
- As soon as the path is clear (>= 40 cm, or consecutive open-space no-echo readings):
  * Both feet servos immediately turn OFF (PWM disabled).

Run on the Orange Pi (stop guidebot.service first if enabled on boot):
    sudo systemctl stop guidebot 2>/dev/null; sudo python3 -m tools.obstacle_demo_test
"""

import argparse
import math
from pathlib import Path
import signal
import sys
import time

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from guidebot.robot_devices import Speech, maximize_alsa_volume
from tools.servo_sequence_test import PCA9685
from tools.ultrasonic_test import TRIG, ECHO, measure

DEFAULT_AUDIO = 'plughw:CARD=CD002AUDIO,DEV=0'
DEFAULT_MESSAGE = 'There is something blocking the way.'
DEFAULT_HIGH_US = 2000
DEFAULT_LOW_US = 1000
DEFAULT_STEP_TIME = 0.45


class ObstacleDemo:
    """Continuously alternate feet servos while blocked; stop immediately when clear."""

    def __init__(self, controller, speech, *, left_channel=3, right_channel=2,
                 high_us=DEFAULT_HIGH_US, low_us=DEFAULT_LOW_US,
                 step_time=DEFAULT_STEP_TIME, threshold_cm=35.0, clear_cm=40.0,
                 cooldown=4.0, clear_confirm=2, timeout_clear=3,
                 message=DEFAULT_MESSAGE, write=print):
        if left_channel == right_channel or left_channel not in range(4) or right_channel not in range(4):
            raise ValueError('Feet channels must be two distinct channels from 0 to 3.')
        self.controller = controller
        self.speech = speech
        self.left_channel = left_channel
        self.right_channel = right_channel
        self.high_us = high_us
        self.low_us = low_us
        self.step_time = step_time
        self.threshold_cm = threshold_cm
        self.clear_cm = max(clear_cm, threshold_cm)
        self.cooldown = cooldown
        self.clear_confirm = max(1, clear_confirm)
        self.timeout_clear = max(1, timeout_clear)
        self.message = message
        self.write = write
        self.motors_running = False
        self.last_speech = -math.inf
        self.clear_streak = 0
        self.miss_streak = 0
        self._phase = 0
        self._next_phase_at = -math.inf
        self._active_channel = None
        self._phases = (
            (self.left_channel, self.high_us),
            (self.left_channel, self.low_us),
            (self.right_channel, self.high_us),
            (self.right_channel, self.low_us),
        )

    def _advance_step(self, now):
        """Drive the next alternating foot pulse whenever the phase timer expires."""
        if not self.motors_running:
            self.motors_running = True
            self._phase = 0
            self._next_phase_at = now
        if now < self._next_phase_at:
            return
        channel, pulse_us = self._phases[self._phase]
        other = self.right_channel if channel == self.left_channel else self.left_channel
        if self._active_channel is not None and self._active_channel != channel:
            self.controller.off(other)
        self.controller.pulse(channel, pulse_us)
        self._active_channel = channel
        self._phase = (self._phase + 1) % len(self._phases)
        self._next_phase_at = now + self.step_time

    def stop_motors(self):
        was_running = self.motors_running
        self.motors_running = False
        self._active_channel = None
        self._next_phase_at = -math.inf
        self.controller.off(self.left_channel)
        self.controller.off(self.right_channel)
        if was_running:
            self.write(f'  -> Path CLEAR: feet servos {self.left_channel} & {self.right_channel} STOPPED.')

    def _maybe_speak(self, now):
        if self.speech.active:
            return False
        if now - self.last_speech < self.cooldown:
            return False
        self.last_speech = now
        self.speech.say(self.message)
        self.write(f'  -> Speaking (100% max): "{self.message}"')
        return True

    def handle_reading(self, now, distance_cm):
        """Update alternating feet servos and speech from one ultrasonic sample.

        Returns True while obstacle is active (servos stepping), False when clear.
        """
        if distance_cm is None:
            self.miss_streak += 1
            if self.motors_running and self.miss_streak >= self.timeout_clear:
                self.stop_motors()
            elif self.motors_running:
                self._advance_step(now)
            return self.motors_running

        self.miss_streak = 0

        if distance_cm < self.threshold_cm:
            self.clear_streak = 0
            if not self.motors_running:
                self.write(
                    f'BLOCKED at {distance_cm:.1f} cm (< {self.threshold_cm:g} cm)! '
                    f'Stepping feet {self.left_channel} & {self.right_channel} '
                    f'({self.high_us} <-> {self.low_us} us)...'
                )
            self._advance_step(now)
            self._maybe_speak(now)
            return True

        if distance_cm >= self.clear_cm:
            self.clear_streak += 1
            if self.motors_running and self.clear_streak >= self.clear_confirm:
                self.stop_motors()
            elif self.motors_running:
                self._advance_step(now)
            return self.motors_running

        # Inside hysteresis band (threshold_cm <= distance < clear_cm): keep stepping if active.
        if self.motors_running:
            self._advance_step(now)
            self._maybe_speak(now)
        return self.motors_running


def _stop_signal(*_):
    raise KeyboardInterrupt


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bus', type=int, default=0, help='PCA9685 I2C bus (default: 0).')
    parser.add_argument('--left-foot', type=int, default=3, choices=range(4),
                        help='PCA9685 channel for left foot servo (default: 3).')
    parser.add_argument('--right-foot', type=int, default=2, choices=range(4),
                        help='PCA9685 channel for right foot servo (default: 2).')
    parser.add_argument('--high-us', type=int, default=DEFAULT_HIGH_US,
                        help=f'High stride pulse width in us (default: {DEFAULT_HIGH_US}).')
    parser.add_argument('--low-us', type=int, default=DEFAULT_LOW_US,
                        help=f'Low stride pulse width in us (default: {DEFAULT_LOW_US}).')
    parser.add_argument('--step-time', type=float, default=DEFAULT_STEP_TIME,
                        help=f'Seconds per half-step stride (default: {DEFAULT_STEP_TIME}).')
    parser.add_argument('--threshold', type=float, default=35.0,
                        help='Trigger distance in cm (default: 35).')
    parser.add_argument('--clear', type=float, default=40.0,
                        help='Clear distance in cm to stop servos (default: 40).')
    parser.add_argument('--cooldown', type=float, default=4.0,
                        help='Seconds between repeated voice warnings while blocked (default: 4).')
    parser.add_argument('--interval', type=float, default=0.15,
                        help='Seconds between ultrasonic readings (default: 0.15).')
    parser.add_argument('--audio-device', default=DEFAULT_AUDIO,
                        help=f'ALSA output device (default: {DEFAULT_AUDIO}).')
    parser.add_argument('--speech-amplitude', type=int, choices=range(201), default=200,
                        metavar='0-200', help='eSpeak amplitude 0-200 (default: 200 = 100%% max).')
    parser.add_argument('--message', default=DEFAULT_MESSAGE,
                        help='Spoken warning when an obstacle is detected.')
    parser.add_argument('--no-startup-speech', action='store_true',
                        help='Skip the startup announcement.')
    args = parser.parse_args(argv)

    if args.left_foot == args.right_foot:
        parser.error('--left-foot and --right-foot must be different channels.')
    if not 500 <= args.high_us <= 2500 or not 500 <= args.low_us <= 2500:
        parser.error('--high-us and --low-us must be between 500 and 2500.')
    if not 2 <= args.threshold <= 400 or not 2 <= args.clear <= 400:
        parser.error('--threshold and --clear must be between 2 and 400 cm.')
    if args.step_time <= 0 or args.cooldown < 0 or args.interval < 0.06:
        parser.error('--step-time must be > 0, --cooldown >= 0, and --interval >= 0.06 s.')

    old_sigterm = signal.signal(signal.SIGTERM, _stop_signal)
    speech = None
    controller = None
    bus = None
    try:
        import gpiod
        from gpiod.line import Direction, Value, Edge, Clock, Bias
        from smbus import SMBus

        maximize_alsa_volume(args.audio_device)
        speech = Speech(args.audio_device, args.speech_amplitude, maximize_volume=True)
        bus = SMBus(args.bus)
        controller = PCA9685(bus)
        controller.configure()

        with gpiod.Chip('/dev/gpiochip0') as chip:
            if chip.get_info().label != '1c20800.pinctrl':
                raise RuntimeError('Unexpected GPIO controller; check the Orange Pi pin mapping.')

        config = {
            TRIG: gpiod.LineSettings(direction=Direction.OUTPUT, output_value=Value.INACTIVE),
            ECHO: gpiod.LineSettings(direction=Direction.INPUT, edge_detection=Edge.BOTH,
                                     event_clock=Clock.MONOTONIC, bias=Bias.DISABLED),
        }

        demo = ObstacleDemo(
            controller,
            speech,
            left_channel=args.left_foot,
            right_channel=args.right_foot,
            high_us=args.high_us,
            low_us=args.low_us,
            step_time=args.step_time,
            threshold_cm=args.threshold,
            clear_cm=args.clear,
            cooldown=args.cooldown,
            message=args.message,
        )

        print('=== GuideBot Continuous Alternating Feet Obstacle Demo ===', flush=True)
        print(
            f'Feet servos : Channel {args.left_foot} & Channel {args.right_foot} '
            f'(alternating {args.high_us} <-> {args.low_us} us every {args.step_time:g}s while blocked)',
            flush=True,
        )
        print(f'Ultrasonic  : Step < {args.threshold:g} cm | Stop >= {max(args.clear, args.threshold):g} cm', flush=True)
        print(f'Speaker     : {args.audio_device} (ALSA 100% + amplitude {args.speech_amplitude})', flush=True)
        print('Hold an object in front -> feet step continuously & speaker warns. Remove object -> stops. Ctrl+C quits.\n', flush=True)

        if not args.no_startup_speech:
            speech.say('Guide Bot obstacle test ready.')

        with gpiod.request_lines('/dev/gpiochip0', consumer='guidebot-obstacle-demo',
                                 config=config, event_buffer_size=16) as request:
            try:
                time.sleep(0.1)
                while True:
                    try:
                        cm = measure(request, Value.INACTIVE, Value.ACTIVE,
                                     gpiod.EdgeEvent.Type.RISING_EDGE,
                                     gpiod.EdgeEvent.Type.FALLING_EDGE)
                    except (TimeoutError, ValueError) as error:
                        demo.handle_reading(time.monotonic(), None)
                        print(f'Ultrasonic: open/no echo ({error})', flush=True)
                        time.sleep(args.interval)
                        continue

                    running = demo.handle_reading(time.monotonic(), cm)
                    state = f'BLOCKED - STEPPING ({args.high_us}<->{args.low_us} us)' if running else 'CLEAR - STOPPED'
                    print(f'Distance: {cm:5.1f} cm [{state}]', flush=True)
                    time.sleep(args.interval)
            finally:
                request.set_value(TRIG, Value.INACTIVE)
        return 0
    except KeyboardInterrupt:
        print('\nDemo stopped cleanly; all servo channels disabled.', flush=True)
        return 0
    except (OSError, RuntimeError, ValueError, ImportError, AttributeError) as error:
        print(f'Demo stopped with error: {error}', flush=True)
        return 1
    finally:
        signal.signal(signal.SIGTERM, old_sigterm)
        if speech is not None:
            speech.close()
        if controller is not None:
            try:
                controller.off_all()
            except OSError:
                pass
        if bus is not None:
            bus.close()


if __name__ == '__main__':
    raise SystemExit(main())
