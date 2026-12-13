"""Integrated navigation and failures exercised without GPIO or a sound card."""

import json
from pathlib import Path
import tempfile
import unittest
import sys
from unittest.mock import Mock, patch

from guidebot.database import CampusDatabase, DEFAULT_DATABASE
from guidebot.robot import RobotSession, load_calibration, CALIBRATION, main, hit
from guidebot.robot_devices import (
    BenchMotion,
    FEET_ROUTINE,
    FOOT_BACKWARD_US,
    FOOT_FORWARD_US,
    FOOT_STEP_US,
    FOOT_STRAIGHT_US,
    RangeSensor,
    Speech,
    WALK_ROUTINE,
)


class RobotTests(unittest.TestCase):
    def setUp(self):
        self.speech = Mock()
        self.speech.active = False
        self.motion = Mock()
        self.session = RobotSession(CampusDatabase(DEFAULT_DATABASE), self.speech, self.motion)

    def test_arrival_hysteresis_cooldown_and_dropouts(self):
        for now, cm in ((0, 30), (1, None), (2, 30), (3, 47)):
            self.session.tick(now, cm)
        self.assertEqual(self.speech.say.call_count, 1)
        self.session.tick(4, 60)
        self.session.tick(5, 30)
        self.assertEqual(self.speech.say.call_count, 1)
        self.session.tick(20, 60)
        self.session.tick(21, 30)
        self.assertEqual(self.speech.say.call_count, 2)
        self.motion.start_feet_routine.assert_called_with()

    def test_menu_interrupts_speech_and_destination_is_spoken(self):
        self.session.say('Welcome')
        self.motion.routine_active = True
        self.session.action('menu')
        self.speech.close.assert_called_once()
        self.motion.stop.assert_called_once()
        self.assertFalse(self.session.talking)
        self.session.action('destination:library')
        self.assertEqual(self.session.page, 'face')
        text = self.speech.say.call_args.args[0]
        self.assertIn('fictional campus directions', text)
        self.assertIn('Library', text)
        self.motion.start_routine.assert_called_once_with()

    def test_speaking_routine_stops_when_speech_finishes(self):
        self.speech.active = True
        self.session.action('destination:library')
        self.motion.routine_active = True
        self.session.tick(0.1, None)
        self.motion.stop.assert_not_called()
        self.speech.active = False
        self.session.tick(0.5, None)
        self.motion.stop.assert_called_once()

    def test_detection_speaks_measured_distance_and_logs_trigger(self):
        with patch('builtins.print') as log:
            self.session.tick(0, 30.2)
        message = self.speech.say.call_args.args[0]
        self.assertTrue(message.startswith('Object detected at 30 centimeters. '))
        self.assertIn('campus information assistant', message)
        log.assert_called_once_with(
            'Ultrasonic: object detected at 30.2 cm (trigger <45 cm).', flush=True)
        self.assertEqual(self.session.last_message, message)

    def test_exact_trigger_and_rearm_boundaries(self):
        self.session.tick(0, 45)
        self.speech.say.assert_not_called()
        self.session.tick(1, 44.9)
        self.assertEqual(self.speech.say.call_count, 1)
        # Holding close, hovering inside the re-arm gap, or missing an echo
        # must not create a second arrival, even after the cooldown.
        for stamp, distance in ((16, 30), (17, 49.9), (18, None), (19, 30)):
            self.session.tick(stamp, distance)
        self.assertEqual(self.speech.say.call_count, 1)
        self.session.tick(20, 50)
        self.session.tick(21, 44.9)
        self.assertEqual(self.speech.say.call_count, 2)

    def test_arrival_does_not_repeat_until_full_cooldown(self):
        self.session.tick(0, 30)
        self.session.tick(1, 50)
        self.session.tick(14.9, 30)
        self.assertEqual(self.speech.say.call_count, 1)
        self.session.tick(14.95, 50)
        self.session.tick(15, 30)
        self.assertEqual(self.speech.say.call_count, 2)

    def test_repeat_disabled_during_playback_then_replays_same_text(self):
        self.session.action('repeat')
        self.speech.say.assert_not_called()
        self.session.say('Remember this')
        self.session.action('repeat')
        self.assertEqual(self.speech.say.call_count, 1)
        self.session.tick(0, None)
        self.session.action('repeat')
        self.assertEqual(self.speech.say.call_count, 2)
        self.speech.say.assert_called_with('Remember this')

    def test_no_greeting_over_menu_or_active_audio(self):
        self.session.action('menu')
        self.session.tick(0, 30)
        self.speech.say.assert_not_called()
        self.session.action('home')
        self.session.tick(20, 60)
        self.speech.active = True
        self.session.tick(21, 30)
        self.speech.say.assert_not_called()

    def test_motion_is_optional_and_channel_tests_are_explicit(self):
        self.session.motion = None
        self.session.action('motor:0')
        self.session.action('destination:registrar')
        self.motion.start.assert_not_called()
        self.session.motion = self.motion
        self.session.action('motor:3')
        self.motion.start.assert_called_once_with(3)

    def test_calibration_real_file_and_reject_invalid_orientation_or_nan(self):
        self.assertEqual(len(load_calibration(CALIBRATION)), 2)
        data = json.loads(CALIBRATION.read_text())
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'calibration.json'
            for key, value in [('width', 320), ('coefficients', [[float('nan'), 1, 1], [1, 1, 1]])]:
                bad = dict(data, **{key: value})
                path.write_text(json.dumps(bad))
                with self.assertRaises(ValueError):
                    load_calibration(path)

    def test_check_never_opens_hardware(self):
        with patch('guidebot.robot_devices.ServoDevice') as servo:
            self.assertEqual(main(['--check']), 0)
            servo.assert_not_called()

    def test_hit_targets_ignore_gaps(self):
        buttons = [((10, 20, 80, 90), 'repeat')]
        self.assertEqual(hit(buttons, (40, 50)), 'repeat')
        self.assertIsNone(hit(buttons, (100, 100)))

    def test_runtime_failure_closes_all_opened_devices(self):
        with patch('guidebot.robot_devices.Speech') as speech, \
                patch('guidebot.robot_devices.ServoDevice') as servo, \
                patch('guidebot.robot_devices.RangeSensor') as sensor, \
                patch('tools.tft_touch_calibrate.Hardware') as hardware, \
                patch.dict(sys.modules, {'PIL': Mock()}):
            sensor.return_value.snapshot.side_effect = OSError('sensor failure')
            self.assertEqual(main([]), 1)
            speech.return_value.close.assert_called_once()
            servo.return_value.close.assert_called_once()
            sensor.return_value.close.assert_called_once()
            hardware.return_value.__exit__.assert_called_once()

    def test_no_motors_flag_skips_opening_servo_device(self):
        with patch('guidebot.robot_devices.Speech') as speech, \
                patch('guidebot.robot_devices.ServoDevice') as servo, \
                patch('guidebot.robot_devices.RangeSensor') as sensor, \
                patch('tools.tft_touch_calibrate.Hardware') as hardware, \
                patch.dict(sys.modules, {'PIL': Mock()}):
            sensor.return_value.snapshot.side_effect = OSError('sensor failure')
            self.assertEqual(main(['--no-motors']), 1)
            speech.return_value.close.assert_called_once()
            servo.assert_not_called()
            sensor.return_value.close.assert_called_once()
            hardware.return_value.__exit__.assert_called_once()

    def test_display_open_failure_still_disables_servo_outputs(self):
        with patch('guidebot.robot_devices.Speech') as speech, \
                patch('guidebot.robot_devices.ServoDevice') as servo, \
                patch('guidebot.robot_devices.RangeSensor') as sensor, \
                patch('tools.tft_touch_calibrate.Hardware') as hardware, \
                patch.dict(sys.modules, {'PIL': Mock()}):
            hardware.return_value.__enter__.side_effect = OSError('SPI missing')
            self.assertEqual(main([]), 1)
            speech.return_value.close.assert_called_once()
            servo.return_value.close.assert_called_once()
            sensor.assert_not_called()


class DeviceTests(unittest.TestCase):
    def test_motion_is_timed_serial_and_disables_output(self):
        controller = Mock()
        now = [0]
        motion = BenchMotion(controller, lambda: now[0])
        motion.start(2)
        motion.start(3)  # Cannot overlap.
        for value in range(5):
            now[0] = value
            motion.update()
            motion.update()  # No extra step before deadline.
        self.assertEqual([c.args for c in controller.pulse.call_args_list],
                         [(2, n) for n in (1500, 700, 2300, 1500)])
        controller.off.assert_called_once_with(2)
        self.assertFalse(motion.active)
        motion.close()
        controller.off_all.assert_called_once()

    def test_four_servo_walk_routine_alternates_all_limbs_and_stops_cleanly(self):
        controller = Mock()
        now = [0.0]
        motion = BenchMotion(controller, lambda: now[0])
        motion.start_routine()
        self.assertTrue(motion.active)
        self.assertTrue(motion.routine_active)
        # Advance across a full 4-limb cycle + wrap back to channel 0.
        for _ in range(len(WALK_ROUTINE) + 1):
            motion.update()
            now[0] = motion.deadline
        calls = [c.args for c in controller.pulse.call_args_list]
        # Verify limb switch order: 0 -> 3 -> 1 -> 2 -> 0.
        order = []
        for ch, _ in calls:
            if not order or order[-1] != ch:
                order.append(ch)
        self.assertEqual(order, [0, 3, 1, 2, 0])
        # Hands keep full 2000 -> 1000 us wave; feet smoothly step straight -> forward -> straight.
        hand_0 = [p for ch, p in calls[:-1] if ch == 0]
        hand_1 = [p for ch, p in calls[:-1] if ch == 1]
        self.assertEqual(hand_0, [2000, 1000])
        self.assertEqual(hand_1, [2000, 1000])
        for foot_ch in (2, 3):
            foot_pulses = [p for ch, p in calls if ch == foot_ch]
            straight = FOOT_STRAIGHT_US[foot_ch]
            forward = FOOT_FORWARD_US[foot_ch]
            self.assertEqual(foot_pulses[0], straight)
            self.assertEqual(foot_pulses[-1], straight)
            self.assertEqual(min(foot_pulses), min(straight, forward))
            self.assertEqual(max(foot_pulses), max(straight, forward))
            self.assertTrue(all(abs(b - a) <= FOOT_STEP_US for a, b in zip(foot_pulses, foot_pulses[1:])))
        # Each limb was disabled before switching to the next limb.
        self.assertEqual([c.args[0] for c in controller.off.call_args_list], [0, 3, 1, 2])
        motion.stop()
        self.assertFalse(motion.active)
        self.assertFalse(motion.routine_active)
        self.assertEqual([c.args[0] for c in controller.off.call_args_list][-4:], [0, 1, 2, 3])

    def test_feet_only_routine_moves_only_channels_2_and_3(self):
        controller = Mock()
        now = [0.0]
        motion = BenchMotion(controller, lambda: now[0])
        motion.start_feet_routine()
        for _ in range(len(FEET_ROUTINE) + 1):
            motion.update()
            now[0] = motion.deadline
        calls = [c.args for c in controller.pulse.call_args_list]
        # Hands (channels 0 and 1) must never be pulsed during feet-only object reaction.
        pulsed_channels = {ch for ch, _ in calls}
        self.assertEqual(pulsed_channels, {2, 3})
        # Verify smooth calibrated 50-deg backward stride on obstacle detection (Ch2: 900->1450->900, Ch3: 1150->600->1150).
        for foot_ch in (2, 3):
            foot_pulses = [p for ch, p in calls[:-1] if ch == foot_ch]
            straight = FOOT_STRAIGHT_US[foot_ch]
            backward = FOOT_BACKWARD_US[foot_ch]
            self.assertEqual(foot_pulses[0], straight)
            self.assertEqual(foot_pulses[-1], straight)
            self.assertEqual(min(foot_pulses), min(straight, backward))
            self.assertEqual(max(foot_pulses), max(straight, backward))
            self.assertTrue(all(abs(b - a) <= FOOT_STEP_US for a, b in zip(foot_pulses, foot_pulses[1:])))
        # Channel 2 turned off before switching to channel 3, and channel 3 before wrapping to 2.
        self.assertEqual([c.args[0] for c in controller.off.call_args_list], [2, 3])
        motion.stop()

    def test_stop_mid_sweep_returns_foot_smoothly_to_straight_center(self):
        controller = Mock()
        now = [0.0]
        motion = BenchMotion(controller, lambda: now[0], sleep=lambda _: None)
        motion.start_feet_routine()
        # Advance partway into Right foot (Ch 2) forward stride away from calibrated straight (900 us).
        for _ in range(6):
            motion.update()
            now[0] = motion.deadline
        self.assertNotEqual(controller.pulse.call_args_list[-1].args[1], FOOT_STRAIGHT_US[2])
        motion.stop()
        # Final pulse before turning channels off must be calibrated straight (900 us) on Ch 2.
        self.assertEqual(controller.pulse.call_args_list[-1].args, (2, FOOT_STRAIGHT_US[2]))
        self.assertEqual([c.args[0] for c in controller.off.call_args_list][-4:], [0, 1, 2, 3])

    def test_failed_player_launch_terminates_synthesizer(self):
        source = Mock()
        source.poll.return_value = None
        with patch('guidebot.robot_devices.subprocess.Popen', side_effect=[source, OSError('missing aplay')]):
            speech = Speech('USB')
            with self.assertRaises(OSError):
                speech.say('Hello')
        source.terminate.assert_called_once()
        source.wait.assert_called_once()
        source.stdout.close.assert_called_once()
        self.assertFalse(speech.active)

    def test_speech_maximizes_alsa_volume_before_every_utterance(self):
        source = Mock()
        player = Mock()
        with patch('guidebot.robot_devices.maximize_alsa_volume') as maximize, \
                patch('guidebot.robot_devices.subprocess.Popen', side_effect=[source, player, source, player]):
            speech = Speech('plughw:CARD=CD002AUDIO,DEV=0')
            speech.say('First')
            speech.say('Second')
        self.assertEqual(maximize.call_count, 3)

    def test_playback_failure_is_reported_and_processes_reaped(self):
        speech = Speech('USB')
        speech.children = [Mock(), Mock()]
        speech.children[0].poll.return_value = 0
        speech.children[1].poll.return_value = 1
        with self.assertRaises(RuntimeError):
            _ = speech.active
        self.assertEqual(speech.children, [])

    def test_stale_sensor_cannot_trigger_greeting(self):
        import threading
        sensor = RangeSensor.__new__(RangeSensor)
        sensor.lock = threading.Lock()
        sensor.sample = (20, None, 10)
        with patch('guidebot.robot_devices.time.monotonic', return_value=13):
            self.assertEqual(sensor.snapshot(), (None, 'Sensor reading stale'))


if __name__ == '__main__':
    unittest.main()
