"""Simulated tests for continuous alternating obstacle stepping + 100% max speaker."""

import unittest
from unittest.mock import Mock

from guidebot.robot_devices import Speech
from tools.obstacle_demo_test import (
    DEFAULT_HIGH_US,
    DEFAULT_LOW_US,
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
            left_channel=2,
            right_channel=3,
            high_us=DEFAULT_HIGH_US,
            low_us=DEFAULT_LOW_US,
            step_time=0.5,
            threshold_cm=35.0,
            clear_cm=40.0,
            cooldown=4.0,
            clear_confirm=2,
            timeout_clear=3,
            write=lambda _: None,
            **kwargs,
        )
        return demo, controller, speech

    def test_servos_alternate_full_strides_continuously_while_blocked_then_stop_when_clear(self):
        demo, controller, speech = self.make_demo()

        # Clear initially -> no motion, no speech.
        self.assertFalse(demo.handle_reading(0.0, 80.0))
        controller.pulse.assert_not_called()
        speech.say.assert_not_called()

        # Blocked -> immediately starts alternating 2(2000) -> 2(1000) -> 3(2000) -> 3(1000) -> 2(2000).
        for stamp in (1.0, 1.2, 1.5, 2.0, 2.5, 3.0):
            self.assertTrue(demo.handle_reading(stamp, 15.0))

        self.assertEqual([call.args for call in controller.pulse.call_args_list], [
            (2, 2000),
            (2, 1000),
            (3, 2000),
            (3, 1000),
            (2, 2000),
        ])
        speech.say.assert_called_once_with(DEFAULT_MESSAGE)

        # Cooldown elapsed while still blocked -> speaks again while continuing to step.
        self.assertTrue(demo.handle_reading(5.5, 18.0))
        self.assertEqual(speech.say.call_count, 2)

        # Two consecutive clear readings stop both feet immediately.
        self.assertTrue(demo.handle_reading(6.0, 60.0))
        self.assertFalse(demo.handle_reading(6.2, 65.0))
        self.assertEqual([call.args[0] for call in controller.off.call_args_list][-2:], [2, 3])

    def test_consecutive_no_echo_timeouts_stop_servos_safely(self):
        demo, controller, _ = self.make_demo()
        self.assertTrue(demo.handle_reading(0.0, 15.0))
        self.assertTrue(demo.handle_reading(0.2, None))
        self.assertTrue(demo.handle_reading(0.4, None))
        self.assertFalse(demo.handle_reading(0.6, None))
        self.assertEqual([call.args[0] for call in controller.off.call_args_list][-2:], [2, 3])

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
