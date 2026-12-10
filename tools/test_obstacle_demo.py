"""Simulated tests for continuous obstacle hold + steady 2000 us feet demo."""

import unittest
from unittest.mock import Mock

from guidebot.robot_devices import Speech
from tools.obstacle_demo_test import DEFAULT_MESSAGE, DEFAULT_PULSE_US, ObstacleDemo


class ObstacleDemoTests(unittest.TestCase):
    def make_demo(self, **kwargs):
        controller = Mock()
        speech = Mock()
        speech.active = False
        demo = ObstacleDemo(
            controller,
            speech,
            left_channel=0,
            right_channel=1,
            threshold_cm=35.0,
            clear_cm=40.0,
            cooldown=4.0,
            clear_confirm=2,
            timeout_clear=3,
            write=lambda _: None,
            **kwargs,
        )
        return demo, controller, speech

    def test_servos_stay_running_continuously_while_object_is_active_and_stop_when_clear(self):
        demo, controller, speech = self.make_demo()

        # Clear initially -> servos never started.
        self.assertFalse(demo.handle_reading(0.0, 80.0))
        controller.pulse.assert_not_called()
        speech.say.assert_not_called()

        # Object enters < 35 cm -> start servos 0 and 1 at 2000 us and speak.
        self.assertTrue(demo.handle_reading(1.0, 20.0))
        self.assertEqual([call.args for call in controller.pulse.call_args_list], [
            (0, DEFAULT_PULSE_US),
            (1, DEFAULT_PULSE_US),
        ])
        speech.say.assert_called_once_with(DEFAULT_MESSAGE)

        # Object stays in front -> servos MUST NOT stop (still running, no redundant off).
        self.assertTrue(demo.handle_reading(2.0, 22.0))
        self.assertTrue(demo.handle_reading(3.0, 18.0))
        controller.off.assert_not_called()
        self.assertEqual(speech.say.call_count, 1)

        # Cooldown elapsed while still blocked -> speaks again while servos stay ON.
        self.assertTrue(demo.handle_reading(5.5, 19.0))
        self.assertEqual(speech.say.call_count, 2)
        controller.off.assert_not_called()

        # Single clear reading does not glitch-stop; second consecutive clear reading stops servos.
        self.assertTrue(demo.handle_reading(6.0, 60.0))
        controller.off.assert_not_called()
        self.assertFalse(demo.handle_reading(6.2, 65.0))
        self.assertEqual([call.args[0] for call in controller.off.call_args_list], [0, 1])

    def test_consecutive_no_echo_timeouts_stop_servos_safely(self):
        demo, controller, _ = self.make_demo()
        self.assertTrue(demo.handle_reading(0.0, 15.0))
        # One or two missed echoes keep running; third consecutive timeout stops safely.
        self.assertTrue(demo.handle_reading(0.2, None))
        self.assertTrue(demo.handle_reading(0.4, None))
        controller.off.assert_not_called()
        self.assertFalse(demo.handle_reading(0.6, None))
        self.assertEqual([call.args[0] for call in controller.off.call_args_list], [0, 1])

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
