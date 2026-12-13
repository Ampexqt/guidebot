"""Simulated tests for smooth calibrated backward obstacle stepping + 100% max speaker."""

import unittest
from unittest.mock import Mock

from guidebot.robot_devices import (
    FOOT_BACKWARD_US,
    FOOT_STEP_US,
    FOOT_STRAIGHT_US,
    Speech,
)
from tools.obstacle_demo_test import (
    DEFAULT_MESSAGE,
    ObstacleDemo,
)


class ObstacleDemoTests(unittest.TestCase):
    def make_demo(self, **kwargs):
        controller = Mock()
        speech = Mock()
        speech.active = False
        demo = ObstacleDemo(
            controller,
            speech,
            left_channel=3,
            right_channel=2,
            threshold_cm=35.0,
            clear_cm=40.0,
            cooldown=4.0,
            clear_confirm=2,
            timeout_clear=3,
            write=lambda _: None,
            sleep=lambda _: None,
            **kwargs,
        )
        return demo, controller, speech

    def test_servos_alternate_smooth_calibrated_backward_strides_while_blocked_then_return_straight(self):
        demo, controller, speech = self.make_demo()

        # Clear initially -> no motion, no speech.
        self.assertFalse(demo.handle_reading(0.0, 80.0))
        controller.pulse.assert_not_called()
        speech.say.assert_not_called()

        # Blocked -> runs smooth calibrated backward stride on Ch 2 (900->1450->900) then Ch 3 (1150->600->1150).
        now = 1.0
        self.assertTrue(demo.handle_reading(now, 15.0))
        for _ in range(len(demo._phases)):
            now = demo._next_phase_at
            demo.update_motion(now)

        calls = [call.args for call in controller.pulse.call_args_list]
        for foot_ch in (2, 3):
            pulses = [p for ch, p in calls[:-1] if ch == foot_ch]
            straight = FOOT_STRAIGHT_US[foot_ch]
            backward = FOOT_BACKWARD_US[foot_ch]
            self.assertEqual(pulses[0], straight)
            self.assertEqual(pulses[-1], straight)
            self.assertEqual(min(pulses), min(straight, backward))
            self.assertEqual(max(pulses), max(straight, backward))
            self.assertTrue(all(abs(b - a) <= FOOT_STEP_US for a, b in zip(pulses, pulses[1:])))
        speech.say.assert_called_once_with(DEFAULT_MESSAGE)

        # Cooldown elapsed while still blocked -> speaks again while continuing to step.
        self.assertTrue(demo.handle_reading(now + 4.5, 18.0))
        self.assertEqual(speech.say.call_count, 2)

        # Two consecutive clear readings return active foot straight and stop both feet.
        self.assertTrue(demo.handle_reading(now + 5.0, 60.0))
        self.assertFalse(demo.handle_reading(now + 5.2, 65.0))
        self.assertEqual([call.args[0] for call in controller.off.call_args_list][-2:], [3, 2])

    def test_custom_high_low_override_steps_alternate_and_stop(self):
        demo, controller, _ = self.make_demo(high_us=2000, low_us=1000, step_time=0.5)
        for stamp in (1.0, 1.2, 1.5, 2.0, 2.5, 3.0):
            self.assertTrue(demo.handle_reading(stamp, 15.0))
        self.assertEqual([call.args for call in controller.pulse.call_args_list], [
            (3, 2000),
            (3, 1000),
            (2, 2000),
            (2, 1000),
            (3, 2000),
        ])

    def test_consecutive_no_echo_timeouts_stop_servos_safely(self):
        demo, controller, _ = self.make_demo()
        self.assertTrue(demo.handle_reading(0.0, 15.0))
        self.assertTrue(demo.handle_reading(0.2, None))
        self.assertTrue(demo.handle_reading(0.4, None))
        self.assertFalse(demo.handle_reading(0.6, None))
        self.assertEqual([call.args[0] for call in controller.off.call_args_list][-2:], [3, 2])

    def test_does_not_overlap_active_speech(self):
        demo, _, speech = self.make_demo()
        self.assertTrue(demo.handle_reading(0.0, 15.0))
        self.assertEqual(speech.say.call_count, 1)
        speech.active = True
        self.assertTrue(demo.handle_reading(10.0, 15.0))
        self.assertEqual(speech.say.call_count, 1)
        speech.active = False
        self.assertTrue(demo.handle_reading(10.5, 15.0))
        self.assertEqual(speech.say.call_count, 2)

    def test_speech_defaults_to_maximum_amplitude_200(self):
        speech = Speech('USB', maximize_volume=False)
        self.assertEqual(speech.amplitude, 200)


if __name__ == '__main__':
    unittest.main()
