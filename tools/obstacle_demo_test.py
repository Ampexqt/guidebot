#!/usr/bin/env python3
"""Presentation demo: ultrasonic obstacle detection + steady 2000 us feet reaction + 100% max speaker.

Default hardware mapping on Orange Pi One:
- Ultrasonic HC-SR04: TRIG physical 29 (PA7), divided ECHO physical 31 (PA8).
- Feet servos on PCA9685 (I2C bus 0, address 0x40): Channel 0 and Channel 1 driven at a steady 2000 us.
- USB speaker: plughw:CARD=CD002AUDIO,DEV=0 at 100% ALSA mixer volume and eSpeak amplitude 200.

Run on the Orange Pi:
    sudo python3 -m tools.obstacle_demo_test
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

from guidebot.robot_devices import Speech
from tools.servo_sequence_test import PCA9685
from tools.ultrasonic_test import TRIG, ECHO, measure

DEFAULT_AUDIO = 'plughw:CARD=CD002AUDIO,DEV=0'
DEFAULT_MESSAGE = 'There is something blocking the way. Stepping backwards.'
DEFAULT_PULSE_US = 2000
DEFAULT_HOLD_SECONDS = 2.0


def react_feet(controller, left_channel=0, right_channel=1, pulse_us=DEFAULT_PULSE_US,
               hold_seconds=DEFAULT_HOLD_SECONDS, sequential=False,
               sleep=time.sleep, write=print):
    """Drive feet servos (channels 0 and 1) at a steady pulse (default 2000 us), then turn PWM off."""
    if left_channel == right_channel or left_channel not in range(4) or right_channel not in range(4):
        raise ValueError('Feet channels must be two distinct channels from 0 to 3.')
    try:
        if sequential:
            for ch in (left_channel, right_channel):
                write(f'  Feet servo ch {ch}: steady {pulse_us} us for {hold_seconds:g}s')
                controller.pulse(ch, pulse_us)
                sleep(hold_seconds)
                controller.off(ch)
        else:
            write(f'  Feet servos ch {left_channel} & ch {right_channel}: steady {pulse_us} us for {hold_seconds:g}s')
            controller.pulse(left_channel, pulse_us)
            controller.pulse(right_channel, pulse_us)
            sleep(hold_seconds)
    finally:
        controller.off(left_channel)
        controller.off(right_channel)


class ObstacleDemo:
    """Policy for ultrasonic obstacle detection, spoken warning, and steady feet servo reaction."""

    def __init__(self, controller, speech, *, left_channel=0, right_channel=1,
                 pulse_us=DEFAULT_PULSE_US, hold_seconds=DEFAULT_HOLD_SECONDS,
                 sequential=False, threshold_cm=35.0, rearm_cm=45.0, cooldown=4.0,
                 message=DEFAULT_MESSAGE, continuous=False,
                 sleep=time.sleep, write=print):
        self.controller = controller
        self.speech = speech
        self.left_channel = left_channel
        self.right_channel = right_channel
        self.pulse_us = pulse_us
        self.hold_seconds = hold_seconds
        self.sequential = sequential
        self.threshold_cm = threshold_cm
        self.rearm_cm = max(rearm_cm, threshold_cm)
        self.cooldown = cooldown
        self.message = message
        self.continuous = continuous
        self.sleep = sleep
        self.write = write
        self.blocked = False
        self.last_trigger = -math.inf

    def handle_reading(self, now, distance_cm):
        """Process one distance sample. Returns True if a feet reaction ran."""
        if distance_cm is None:
            return False
        was_blocked = self.blocked
        if self.continuous:
            self.blocked = distance_cm < self.threshold_cm
            should_trigger = self.blocked and (now - self.last_trigger >= self.cooldown)
        else:
            self.blocked = distance_cm < (self.rearm_cm if self.blocked else self.threshold_cm)
            should_trigger = (
                self.blocked and not was_blocked and (now - self.last_trigger >= self.cooldown)
            )
        if not should_trigger:
            return False
        self.last_trigger = now
        self.write(
            f'BLOCKED at {distance_cm:.1f} cm (< {self.threshold_cm:g} cm) '
            f'-> Speaking warning & driving servos {self.left_channel} and {self.right_channel} '
            f'at steady {self.pulse_us} us!'
        )
        self.speech.say(self.message)
        react_feet(
            self.controller,
            left_channel=self.left_channel,
            right_channel=self.right_channel,
            pulse_us=self.pulse_us,
            hold_seconds=self.hold_seconds,
            sequential=self.sequential,
            sleep=self.sleep,
            write=self.write,
        )
        return True


def _stop_signal(*_):
    raise KeyboardInterrupt


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bus', type=int, default=0, help='PCA9685 I2C bus (default: 0).')
    parser.add_argument('--left-foot', type=int, default=0, choices=range(4),
                        help='PCA9685 channel for first foot servo (default: 0).')
    parser.add_argument('--right-foot', type=int, default=1, choices=range(4),
                        help='PCA9685 channel for second foot servo (default: 1).')
    parser.add_argument('--pulse-us', type=int, default=DEFAULT_PULSE_US,
                        help=f'Steady pulse width in microseconds (default: {DEFAULT_PULSE_US}).')
    parser.add_argument('--hold', type=float, default=DEFAULT_HOLD_SECONDS,
                        help=f'Seconds to hold {DEFAULT_PULSE_US} us per trigger (default: {DEFAULT_HOLD_SECONDS:g}).')
    parser.add_argument('--sequential', action='store_true',
                        help='Drive servo 0 then servo 1 one at a time instead of together.')
    parser.add_argument('--threshold', type=float, default=35.0,
                        help='Trigger distance in cm (default: 35).')
    parser.add_argument('--rearm', type=float, default=45.0,
                        help='Clear distance in cm to re-arm trigger (default: 45).')
    parser.add_argument('--cooldown', type=float, default=4.0,
                        help='Minimum seconds between reactions (default: 4).')
    parser.add_argument('--interval', type=float, default=0.25,
                        help='Seconds between ultrasonic readings (default: 0.25).')
    parser.add_argument('--audio-device', default=DEFAULT_AUDIO,
                        help=f'ALSA output device (default: {DEFAULT_AUDIO}).')
    parser.add_argument('--speech-amplitude', type=int, choices=range(201), default=200,
                        metavar='0-200', help='eSpeak amplitude 0-200 (default: 200 = 100%% max).')
    parser.add_argument('--message', default=DEFAULT_MESSAGE,
                        help='Spoken warning when an obstacle is detected.')
    parser.add_argument('--continuous', action='store_true',
                        help='Keep repeating while the obstacle remains in front.')
    parser.add_argument('--no-startup-speech', action='store_true',
                        help='Skip the startup announcement.')
    args = parser.parse_args(argv)

    if args.left_foot == args.right_foot:
        parser.error('--left-foot and --right-foot must be different channels.')
    if not 500 <= args.pulse_us <= 2500:
        parser.error('--pulse-us must be between 500 and 2500.')
    if not 2 <= args.threshold <= 400 or not 2 <= args.rearm <= 400:
        parser.error('--threshold and --rearm must be between 2 and 400 cm.')
    if args.hold <= 0 or args.cooldown < 0 or args.interval < 0.06:
        parser.error('--hold must be > 0, --cooldown >= 0, and --interval >= 0.06 s.')

    old_sigterm = signal.signal(signal.SIGTERM, _stop_signal)
    speech = None
    controller = None
    bus = None
    try:
        import gpiod
        from gpiod.line import Direction, Value, Edge, Clock, Bias
        from smbus import SMBus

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
            pulse_us=args.pulse_us,
            hold_seconds=args.hold,
            sequential=args.sequential,
            threshold_cm=args.threshold,
            rearm_cm=args.rearm,
            cooldown=args.cooldown,
            message=args.message,
            continuous=args.continuous,
        )

        print('=== GuideBot Obstacle & Feet Reaction Demo ===', flush=True)
        print(f'Feet servos : Channel {args.left_foot} & Channel {args.right_foot} (steady {args.pulse_us} us, hold {args.hold:g}s)', flush=True)
        print(f'Ultrasonic  : Trigger < {args.threshold:g} cm | Re-arm >= {max(args.rearm, args.threshold):g} cm', flush=True)
        print(f'Speaker     : {args.audio_device} (ALSA 100% + amplitude {args.speech_amplitude})', flush=True)
        print('Place a hand/box/wall in front of the ultrasonic sensor to test. Ctrl+C stops.\n', flush=True)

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
                        print(f'Ultrasonic: no valid reading ({error})', flush=True)
                        time.sleep(args.interval)
                        continue

                    triggered = demo.handle_reading(time.monotonic(), cm)
                    if not triggered:
                        state = 'BLOCKED (waiting for clear/cooldown)' if demo.blocked else 'CLEAR'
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
