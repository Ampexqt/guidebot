"""Simulated tests for the ultrasonic obstacle + steady 2000 us feet demo."""

import unittest
from unittest.mock import Mock

from guidebot.robot_devices import Speech
from tools.obstacle_demo_test import (
    DEFAULT_MESSAGE,
    DEFAULT_PULSE_US,
    ObstacleDemo,
    react_feet,
)


class ObstacleDemoTests(unittest.TestCase):
    def test_react_feet_drives_channels_0_and_1_at_steady_2000_us_then_disables_pwm(self):
        controller = Mock()
        sleeps = []
        react_feet(controller, left_channel=0, right_channel=1,
                   sleep=sleeps.append, write=lambda _: None)
        self.assertEqual([call.args for call in controller.pulse.call_args_list], [
            (0, 2000),
            (1, 2000),
        ])
        self.assertEqual(sleeps, [2.0])
        self.assertEqual([call.args[0] for call in controller.off.call_args_list], [0, 1])

    def test_react_feet_sequential_mode_drives_one_at_a_time_at_2000_us(self):
        controller = Mock()
        sleeps = []
        react_feet(controller, left_channel=0, right_channel=1, sequential=True,
                   hold_seconds=1.5, sleep=sleeps.append, write=lambda _: None)
        self.assertEqual([call.args for call in controller.pulse.call_args_list], [
            (0, 2000),
            (1, 2000),
        ])
        self.assertEqual(sleeps, [1.5, 1.5])
        self.assertEqual([call.args[0] for call in controller.off.call_args_list][-2:], [0, 1])

    def test_obstacle_triggers_speech_and_steady_2000_us_with_hysteresis(self):
        controller = Mock()
        speech = Mock()
        demo = ObstacleDemo(
            controller, speech,
            left_channel=0, right_channel=1,
            threshold_cm=35.0, rearm_cm=45.0, cooldown=4.0,
            sleep=lambda _: None, write=lambda _: None,
        )
        self.assertFalse(demo.handle_reading(0.0, 60.0))
        speech.say.assert_not_called()

        # Object blocks the way -> speak warning & steady 2000 us on channels 0 and 1.
        self.assertTrue(demo.handle_reading(1.0, 20.0))
        speech.say.assert_called_once_with(DEFAULT_MESSAGE)
        self.assertEqual([call.args for call in controller.pulse.call_args_list], [
            (0, DEFAULT_PULSE_US),
            (1, DEFAULT_PULSE_US),
        ])

        # Staying blocked does not re-trigger without clearing >= 45 cm.
        self.assertFalse(demo.handle_reading(10.0, 20.0))
        self.assertFalse(demo.handle_reading(11.0, 40.0))
        self.assertEqual(speech.say.call_count, 1)

        # Clearing >= 45 cm re-arms; bringing object back triggers again.
        self.assertFalse(demo.handle_reading(12.0, 50.0))
        self.assertTrue(demo.handle_reading(13.0, 15.0))
        self.assertEqual(speech.say.call_count, 2)

    def test_continuous_mode_repeats_after_cooldown(self):
        controller = Mock()
        speech = Mock()
        demo = ObstacleDemo(
            controller, speech,
            threshold_cm=35.0, cooldown=4.0, continuous=True,
            sleep=lambda _: None, write=lambda _: None,
        )
        self.assertTrue(demo.handle_reading(0.0, 15.0))
        self.assertFalse(demo.handle_reading(2.0, 15.0))
        self.assertTrue(demo.handle_reading(4.0, 15.0))
        self.assertEqual(speech.say.call_count, 2)

    def test_speech_defaults_to_maximum_amplitude_200(self):
        speech = Speech('USB', maximize_volume=False)
        self.assertEqual(speech.amplitude, 200)


if __name__ == '__main__':
    unittest.main()
