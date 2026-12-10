#!/usr/bin/env python3
"""Interactive 1-by-1 spoken servo channel identification test (Channels 0, 1, 2, 3).

Stops for Enter before each channel, speaks the channel number and current assigned
limb aloud at 100% speaker volume, sweeps ONLY that single servo twice so you can
see which physical limb moves, then turns PWM off cleanly.

Run on the Orange Pi (stop guidebot.service first):
    sudo systemctl stop guidebot 2>/dev/null; sudo python3 -m tools.servo_identify_test
"""

import argparse
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from guidebot.robot_devices import Speech, maximize_alsa_volume
from tools.servo_sequence_test import PCA9685

CHANNELS = (
    (0, 'Left hand'),
    (1, 'Right hand'),
    (2, 'Left foot'),
    (3, 'Right foot'),
)
SWEEP_US = (2000, 1000, 2000, 1000, 1500)
DEFAULT_AUDIO = 'plughw:CARD=CD002AUDIO,DEV=0'


def wait_speech(speech, timeout=8.0):
    deadline = time.monotonic() + timeout
    while speech.active and time.monotonic() < deadline:
        time.sleep(0.05)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bus', type=int, default=0, help='PCA9685 I2C bus (default: 0).')
    parser.add_argument('--audio-device', default=DEFAULT_AUDIO,
                        help=f'ALSA output device (default: {DEFAULT_AUDIO}).')
    parser.add_argument('--speech-amplitude', type=int, choices=range(201), default=200,
                        metavar='0-200', help='eSpeak amplitude 0-200 (default: 200 = 100%% max).')
    args = parser.parse_args(argv)

    speech = None
    controller = None
    bus = None
    try:
        from smbus import SMBus

        maximize_alsa_volume(args.audio_device)
        speech = Speech(args.audio_device, args.speech_amplitude, maximize_volume=True)
        bus = SMBus(args.bus)
        controller = PCA9685(bus)
        controller.configure()

        print('=== GuideBot 1-by-1 Spoken Servo Channel Check ===', flush=True)
        print('Watch which physical limb (Left/Right Hand or Foot) moves on each channel.', flush=True)
        print('Write down the real limb for Channels 0, 1, 2, 3. Ctrl+C stops anytime.\n', flush=True)

        speech.say('Starting servo channel check one by one.')
        wait_speech(speech)

        for channel, label in CHANNELS:
            reply = input(f'\nPress Enter to test Channel {channel} (currently: {label}) [q = quit]: ').strip().lower()
            if reply == 'q':
                break
            msg = f'Testing channel {channel}. Currently assigned to {label}.'
            print(f'  -> {msg}', flush=True)
            speech.say(msg)
            wait_speech(speech)
            try:
                for us in SWEEP_US:
                    print(f'     Channel {channel}: {us} us', flush=True)
                    controller.pulse(channel, us)
                    time.sleep(0.55)
            finally:
                controller.off(channel)
            print(f'  -> Channel {channel} done (PWM off).', flush=True)

        speech.say('Servo channel check finished.')
        wait_speech(speech)
        print('\nFinished! Tell me which physical limb moved for each channel (0, 1, 2, 3).', flush=True)
        return 0
    except (KeyboardInterrupt, EOFError):
        print('\nStopped; all servo channels disabled.', flush=True)
        return 0
    except (OSError, RuntimeError, ValueError, ImportError) as error:
        print(f'Test stopped: {error}', flush=True)
        return 1
    finally:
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
