"""Simulated tests for the ultrasonic obstacle + feet backward demo."""

import unittest
from unittest.mock import Mock

from guidebot.robot_devices import Speech
from tools.obstacle_demo_test import (
    DEFAULT_MESSAGE,
    LEFT_BACKWARD_US,
    NEUTRAL_US,
    RIGHT_BACKWARD_US,
    ObstacleDemo,
    step_backwards,
)


class ObstacleDemoTests(unittest.TestCase):
    def test_step_backwards_drives_channels_0_and_1_then_disables_pwm(self):
        controller = Mock()
        step_backwards(controller, left_channel=0, right_channel=1, steps=2,
                       sleep=lambda _: None, write=lambda _: None)
        expected = [
            (0, LEFT_BACKWARD_US), (0, NEUTRAL_US),
            (1, RIGHT_BACKWARD_US), (1, NEUTRAL_US),
            (0, LEFT_BACKWARD_US), (0, NEUTRAL_US),
            (1, RIGHT_BACKWARD_US), (1, NEUTRAL_US),
        ]
        self.assertEqual([call.args for call in controller.pulse.call_args_list], expected)
        off_channels = [call.args[0] for call in controller.off.call_args_list]
        self.assertEqual(off_channels[-2:], [0, 1])

    def test_obstacle_triggers_speech_and_backward_steps_with_hysteresis(self):
        controller = Mock()
        speech = Mock()
        demo = ObstacleDemo(
            controller, speech,
            left_channel=0, right_channel=1,
            threshold_cm=35.0, rearm_cm=45.0, cooldown=4.0, steps=1,
            sleep=lambda _: None, write=lambda _: None,
        )
        self.assertFalse(demo.handle_reading(0.0, 60.0))
        speech.say.assert_not_called()

        # Object blocks the way -> speak warning & step backwards on channels 0 and 1.
        self.assertTrue(demo.handle_reading(1.0, 20.0))
        speech.say.assert_called_once_with(DEFAULT_MESSAGE)
        self.assertEqual([call.args for call in controller.pulse.call_args_list], [
            (0, LEFT_BACKWARD_US), (0, NEUTRAL_US),
            (1, RIGHT_BACKWARD_US), (1, NEUTRAL_US),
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
            threshold_cm=35.0, cooldown=4.0, steps=1, continuous=True,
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
