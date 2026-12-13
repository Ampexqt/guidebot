#!/usr/bin/env python3
"""Presentation demo: smooth calibrated backward feet stepping while blocked + 100% max speaker.

Behavior:
- While an object/wall is in front of the HC-SR04 ultrasonic sensor (< 35 cm):
  * Feet servos (Channel 2 = Right foot: 900 -> 1450 -> 900 us,
    Channel 3 = Left foot: 1150 -> 600 -> 1150 us) smoothly alternate
    50-degree backward strides one foot at a time.
  * USB speaker speaks "There is something blocking the way." at 100% max volume
    (ALSA 100% unmuted + eSpeak amplitude 200), repeating every cooldown while blocked.
- As soon as the path is clear (>= 40 cm, or consecutive open-space no-echo readings):
  * The active foot smoothly returns to its calibrated straight position (900 / 1150 us)
    and both feet servos turn OFF (PWM disabled).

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

from guidebot.robot_devices import (
    FOOT_BACKWARD_US,
    FOOT_STEP_SECONDS,
    FOOT_STEP_US,
    FOOT_STRAIGHT_US,
    Speech,
    _smooth_foot_steps,
    maximize_alsa_volume,
)
from tools.servo_sequence_test import PCA9685
from tools.ultrasonic_test import TRIG, ECHO, measure

DEFAULT_AUDIO = 'plughw:CARD=CD002AUDIO,DEV=0'
DEFAULT_MESSAGE = 'There is something blocking the way.'
DEFAULT_HIGH_US = FOOT_BACKWARD_US[2]
DEFAULT_LOW_US = FOOT_STRAIGHT_US[2]
DEFAULT_STEP_TIME = FOOT_STEP_SECONDS


class ObstacleDemo:
    """Smoothly alternate calibrated backward feet strides while blocked; return straight when clear."""

    def __init__(self, controller, speech, *, left_channel=3, right_channel=2,
                 high_us=None, low_us=None,
                 step_time=None, threshold_cm=35.0, clear_cm=40.0,
                 cooldown=4.0, clear_confirm=2, timeout_clear=3,
                 message=DEFAULT_MESSAGE, write=print, sleep=time.sleep):
        if left_channel == right_channel or left_channel not in range(4) or right_channel not in range(4):
            raise ValueError('Feet channels must be two distinct channels from 0 to 3.')
        self.controller = controller
        self.speech = speech
        self.left_channel = left_channel
        self.right_channel = right_channel
        self.threshold_cm = threshold_cm
        self.clear_cm = max(clear_cm, threshold_cm)
        self.cooldown = cooldown
        self.clear_confirm = max(1, clear_confirm)
        self.timeout_clear = max(1, timeout_clear)
        self.message = message
        self.write = write
        self.sleep = sleep
        self.motors_running = False
        self.last_speech = -math.inf
        self.clear_streak = 0
        self.miss_streak = 0
        self._phase = 0
        self._next_phase_at = -math.inf
        self._active_channel = None
        self._active_pulse = None

        # Use calibrated smooth backward strides by default; preserve custom high/low/step overrides.
        if high_us is None and low_us is None and step_time is None and {left_channel, right_channel} == {2, 3}:
            self._straight_by_channel = dict(FOOT_STRAIGHT_US)
            self._phases = (
                *_smooth_foot_steps(self.right_channel, FOOT_BACKWARD_US[self.right_channel]),
                *_smooth_foot_steps(self.left_channel, FOOT_BACKWARD_US[self.left_channel]),
            )
        else:
            hi = DEFAULT_HIGH_US if high_us is None else high_us
            lo = DEFAULT_LOW_US if low_us is None else low_us
            dt = DEFAULT_STEP_TIME if step_time is None else step_time
            self._straight_by_channel = {left_channel: lo, right_channel: lo}
            self._phases = (
                (self.left_channel, hi, dt),
                (self.left_channel, lo, dt),
                (self.right_channel, hi, dt),
                (self.right_channel, lo, dt),
            )

    def update_motion(self, now):
        """Advance smooth foot micro-steps between ultrasonic samples while blocked."""
        if self.motors_running:
            self._advance_step(now)

    def _advance_step(self, now):
        """Drive the next alternating smooth foot pulse whenever the phase timer expires."""
        if not self.motors_running:
            self.motors_running = True
            self._phase = 0
            self._next_phase_at = now
        if now < self._next_phase_at:
            return
        channel, pulse_us, step_seconds = self._phases[self._phase]
        other = self.right_channel if channel == self.left_channel else self.left_channel
        if self._active_channel is not None and self._active_channel != channel:
            self.controller.off(other)
        self.controller.pulse(channel, pulse_us)
        self._active_channel = channel
        self._active_pulse = pulse_us
        self._phase = (self._phase + 1) % len(self._phases)
        self._next_phase_at = now + step_seconds

    def _return_active_foot_straight(self):
        ch = self._active_channel
        current = self._active_pulse
        if ch is None or current is None or ch not in self._straight_by_channel:
            return
        target = self._straight_by_channel[ch]
        if current == target:
            return
        step = FOOT_STEP_US if current < target else -FOOT_STEP_US
        pos = current
        while pos != target:
            next_pos = pos + step
            if (step > 0 and next_pos >= target) or (step < 0 and next_pos <= target):
                pos = target
            else:
                pos = next_pos
            self.controller.pulse(ch, pos)
            self.sleep(FOOT_STEP_SECONDS)
        self._active_pulse = target

    def stop_motors(self):
        was_running = self.motors_running
        if was_running:
            self._return_active_foot_straight()
        self.motors_running = False
        self._active_channel = None
        self._active_pulse = None
        self._next_phase_at = -math.inf
        self.controller.off(self.left_channel)
        self.controller.off(self.right_channel)
        if was_running:
            self.write(f'  -> Path CLEAR: feet servos {self.left_channel} & {self.right_channel} returned straight & STOPPED.')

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
                    f'Stepping feet {self.right_channel} & {self.left_channel} smoothly backward...'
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
    parser.add_argument('--high-us', type=int, default=None,
                        help='Optional custom high pulse width in us (default: calibrated smooth backward).')
    parser.add_argument('--low-us', type=int, default=None,
                        help='Optional custom low pulse width in us (default: calibrated straight).')
    parser.add_argument('--step-time', type=float, default=None,
                        help='Optional custom seconds per stride step (default: smooth 35 ms micro-steps).')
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
    if args.high_us is not None and not 500 <= args.high_us <= 2500:
        parser.error('--high-us must be between 500 and 2500.')
    if args.low_us is not None and not 500 <= args.low_us <= 2500:
        parser.error('--low-us must be between 500 and 2500.')
    if not 2 <= args.threshold <= 400 or not 2 <= args.clear <= 400:
        parser.error('--threshold and --clear must be between 2 and 400 cm.')
    if (args.step_time is not None and args.step_time <= 0) or args.cooldown < 0 or args.interval < 0.06:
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

        print('=== GuideBot Smooth Backward Feet Obstacle Demo ===', flush=True)
        print(
            f'Feet servos : Ch {args.right_foot} (900->1450->900 us) & Ch {args.left_foot} (1150->600->1150 us) smooth 50-deg backward',
            flush=True,
        )
        print(f'Ultrasonic  : Step < {args.threshold:g} cm | Stop >= {max(args.clear, args.threshold):g} cm', flush=True)
        print(f'Speaker     : {args.audio_device} (ALSA 100% + amplitude {args.speech_amplitude})', flush=True)
        print('Hold an object in front -> feet step smoothly backward & speaker warns. Remove object -> returns straight & stops. Ctrl+C quits.\n', flush=True)

        if not args.no_startup_speech:
            speech.say('Guide Bot obstacle test ready.')

        with gpiod.request_lines('/dev/gpiochip0', consumer='guidebot-obstacle-demo',
                                 config=config, event_buffer_size=16) as request:
            try:
                time.sleep(0.1)
                next_sensor_at = 0.0
                while True:
                    now = time.monotonic()
                    if now >= next_sensor_at:
                        next_sensor_at = now + args.interval
                        try:
                            cm = measure(request, Value.INACTIVE, Value.ACTIVE,
                                         gpiod.EdgeEvent.Type.RISING_EDGE,
                                         gpiod.EdgeEvent.Type.FALLING_EDGE)
                        except (TimeoutError, ValueError) as error:
                            demo.handle_reading(time.monotonic(), None)
                            print(f'Ultrasonic: open/no echo ({error})', flush=True)
                            continue

                        running = demo.handle_reading(time.monotonic(), cm)
                        state = 'BLOCKED - STEPPING BACKWARD' if running else 'CLEAR - STOPPED'
                        print(f'Distance: {cm:5.1f} cm [{state}]', flush=True)
                    else:
                        demo.update_motion(now)
                    time.sleep(0.02)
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
