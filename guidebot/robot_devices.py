"""Orange Pi adapters. Hardware dependencies are imported only when opened."""

import subprocess
import threading
import time

from tools.servo_sequence_test import PCA9685, PULSES_US


def maximize_alsa_volume(device):
    """Best-effort set ALSA playback mixer controls to 100% unmuted."""
    card = None
    for part in str(device).split(','):
        if 'CARD=' in part:
            card = part.split('CARD=', 1)[1]
            break
    if not card:
        return
    try:
        listed = subprocess.run(
            ['amixer', '-c', card, 'scontrols'],
            capture_output=True, text=True, timeout=2, check=False,
        )
        if listed.returncode != 0:
            return
        for line in listed.stdout.splitlines():
            if "'" not in line:
                continue
            control = line.split("'", 2)[1]
            subprocess.run(
                ['amixer', '-c', card, 'sset', control, '100%', 'unmute'],
                capture_output=True, text=True, timeout=2, check=False,
            )
    except (OSError, subprocess.SubprocessError):
        pass


class Speech:
    def __init__(self, device, amplitude=200, maximize_volume=True):
        if type(amplitude) is not int or not 0 <= amplitude <= 200:
            raise ValueError('Speech amplitude must be an integer from 0 to 200.')
        self.device = device
        self.amplitude = amplitude
        self.maximize_volume = maximize_volume
        self.children = []
        if self.maximize_volume:
            maximize_alsa_volume(device)

    @property
    def active(self):
        if not self.children:
            return False
        codes = [child.poll() for child in self.children]
        if all(code is not None for code in codes):
            self.children = []
            if any(codes):
                raise RuntimeError('Speech playback failed; check the USB audio device.')
            return False
        return True

    def say(self, text):
        self.close()
        if self.maximize_volume:
            maximize_alsa_volume(self.device)
        # No shell: route generated WAV data directly to the named USB device.
        source = subprocess.Popen(['espeak-ng', '-v', 'en-us', '-s', '140',
                                   '-a', str(self.amplitude),
                                   '--stdout', text], stdout=subprocess.PIPE)
        self.children = [source]
        try:
            player = subprocess.Popen(['aplay', '-q', '-D', self.device], stdin=source.stdout)
            self.children.append(player)
        except BaseException:
            self.close()
            raise
        finally:
            source.stdout.close()

    def close(self):
        children, self.children = self.children, []
        for child in children:
            if child.poll() is None:
                child.terminate()
        for child in children:
            try:
                child.wait(timeout=1)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait()


WALK_STEP_SECONDS = 0.35
# Physically calibrated foot positions (Orange Pi One + SG90 mirrored hip mounts):
#   Straight neutral : Ch 2 (Right foot) = 900 us,  Ch 3 (Left foot) = 1150 us
#   Backward (object): Ch 2 = 1450 us (+550 us ~50 deg), Ch 3 = 600 us (-550 us ~50 deg)
#   Forward  (walk)  : Ch 2 = 500 us (-400 us ~36 deg),  Ch 3 = 1550 us (+400 us ~36 deg)
FOOT_STRAIGHT_US = {2: 900, 3: 1150}
FOOT_BACKWARD_US = {2: 1450, 3: 600}
FOOT_FORWARD_US = {2: 500, 3: 1550}
FOOT_STEP_US = 25          # ~2.25 deg per micro-step for smooth gliding motion
FOOT_STEP_SECONDS = 0.035  # 35 ms per micro-step
FOOT_PEAK_SECONDS = 0.10   # Brief hold at stride peak
FOOT_SETTLE_SECONDS = 0.15 # Hold briefly at calibrated straight position before disabling
FOOT_CHANNELS = (2, 3)


def _smooth_foot_steps(channel, target_us):
    """Build a smooth stride (straight -> target_us -> straight)."""
    straight = FOOT_STRAIGHT_US[channel]
    step = FOOT_STEP_US if target_us >= straight else -FOOT_STEP_US
    outbound = list(range(straight, target_us + (1 if step > 0 else -1), step))
    if outbound[-1] != target_us:
        outbound.append(target_us)
    inbound = list(reversed(outbound[:-1]))
    steps = [(channel, pulse_us, FOOT_STEP_SECONDS) for pulse_us in outbound[:-1]]
    steps.append((channel, outbound[-1], FOOT_PEAK_SECONDS))
    steps.extend((channel, pulse_us, FOOT_STEP_SECONDS) for pulse_us in inbound[:-1])
    steps.append((channel, inbound[-1], FOOT_SETTLE_SECONDS))
    return tuple(steps)


WALK_ROUTINE = (
    (0, 2000, WALK_STEP_SECONDS),                   # Right hand forward
    (0, 1000, WALK_STEP_SECONDS),                   # Right hand return
    *_smooth_foot_steps(3, FOOT_FORWARD_US[3]),     # Left foot smooth forward step
    (1, 2000, WALK_STEP_SECONDS),                   # Left hand forward
    (1, 1000, WALK_STEP_SECONDS),                   # Left hand return
    *_smooth_foot_steps(2, FOOT_FORWARD_US[2]),     # Right foot smooth forward step
)
FEET_ROUTINE = (
    *_smooth_foot_steps(2, FOOT_BACKWARD_US[2]),    # Right foot smooth 50-deg backward step
    *_smooth_foot_steps(3, FOOT_BACKWARD_US[3]),    # Left foot smooth 50-deg backward step
)


class BenchMotion:
    """Nonblocking servo motion: single-channel tests, feet-only reaction (2 & 3), or 4-limb gait."""
    def __init__(self, controller, clock=time.monotonic, sleep=time.sleep):
        self.controller, self.clock, self.sleep = controller, clock, sleep
        self.channel = None
        self.routine_active = False
        self._routine = WALK_ROUTINE
        self.index = 0
        self.deadline = 0
        self._active_channel = None
        self._active_pulse = None

    def _return_active_foot_straight(self):
        """Smoothly glide an active foot servo back to its calibrated straight position before disabling."""
        ch = self._active_channel
        current = self._active_pulse
        if ch not in FOOT_CHANNELS or current is None:
            return
        target = FOOT_STRAIGHT_US[ch]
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
            self.sleep(FOOT_SETTLE_SECONDS if pos == target else FOOT_STEP_SECONDS)
        self._active_pulse = target

    @property
    def active(self):
        return self.channel is not None or self.routine_active

    def start(self, channel):
        if self.active:
            return
        if channel not in range(4):
            raise ValueError('Expected servo channel 0-3.')
        self.channel, self.index = channel, 0
        self.deadline = self.clock()

    def start_routine(self):
        """Start continuous 4-servo alternating walking + hand gestures while speaking directions."""
        if self.active:
            self.stop()
        self._routine = WALK_ROUTINE
        self.routine_active = True
        self.index = 0
        self.deadline = self.clock()

    def start_feet_routine(self):
        """Start continuous feet-only reaction (Channels 2 and 3 ONLY; hands 0 and 1 stay off)."""
        if self.active:
            self.stop()
        self._routine = FEET_ROUTINE
        self.routine_active = True
        self.index = 0
        self.deadline = self.clock()

    def stop(self):
        """Return any active foot to default straight (1500 us), then disable channels 0-3."""
        was_active = self.active
        try:
            if was_active:
                self._return_active_foot_straight()
        finally:
            self.channel = None
            self.routine_active = False
            self._active_channel = None
            self._active_pulse = None
            if was_active:
                for ch in range(4):
                    self.controller.off(ch)

    def update(self):
        if not self.active or self.clock() < self.deadline:
            return
        if self.routine_active:
            step = self._routine[self.index]
            if len(step) == 3:
                channel, pulse_us, step_seconds = step
            else:
                channel, pulse_us = step
                step_seconds = WALK_STEP_SECONDS
            # Strictly disable previous limb before energizing next limb to prevent voltage dips.
            if self._active_channel is not None and self._active_channel != channel:
                self.controller.off(self._active_channel)
            self.controller.pulse(channel, pulse_us)
            self._active_channel = channel
            self._active_pulse = pulse_us
            self.index = (self.index + 1) % len(self._routine)
            self.deadline = self.clock() + step_seconds
            return
        if self.index == len(PULSES_US):
            self.controller.off(self.channel)
            self.channel = None
            self._active_channel = None
            self._active_pulse = None
            return
        self.controller.pulse(self.channel, PULSES_US[self.index])
        self._active_channel = self.channel
        self._active_pulse = PULSES_US[self.index]
        self.index += 1
        self.deadline = self.clock() + 1

    def close(self):
        try:
            if self.active:
                self._return_active_foot_straight()
        except OSError:
            pass
        finally:
            self.channel = None
            self.routine_active = False
            self._active_channel = None
            self._active_pulse = None
            self.controller.off_all()


class ServoDevice(BenchMotion):
    def __init__(self):
        from smbus import SMBus
        self.bus = SMBus(0)
        controller = PCA9685(self.bus)
        try:
            controller.configure()
        except BaseException:
            try:
                controller.off_all()
            finally:
                self.bus.close()
            raise
        super().__init__(controller)

    def close(self):
        try:
            super().close()
        finally:
            self.bus.close()


class RangeSensor:
    """One worker exclusively owns the GPIO request; UI reads a locked snapshot."""
    def __init__(self):
        self.stop = threading.Event()
        self.lock = threading.Lock()
        self.sample = (None, 'Starting sensor', 0)
        self.thread = threading.Thread(target=self._run, name='guidebot-range', daemon=True)
        self.thread.start()

    def snapshot(self):
        with self.lock:
            cm, error, stamp = self.sample
        if time.monotonic() - stamp > 2:
            return None, error or 'Sensor reading stale'
        return cm, error

    def _publish(self, cm, error):
        with self.lock:
            self.sample = (cm, error, time.monotonic())

    def _run(self):
        try:
            import gpiod
            from gpiod.line import Direction, Value, Edge, Clock, Bias
            from tools.ultrasonic_test import measure, TRIG, ECHO
            with gpiod.Chip('/dev/gpiochip0') as chip:
                if chip.get_info().label != '1c20800.pinctrl':
                    raise RuntimeError('Unexpected GPIO controller')
            config = {
                TRIG: gpiod.LineSettings(direction=Direction.OUTPUT, output_value=Value.INACTIVE),
                ECHO: gpiod.LineSettings(direction=Direction.INPUT, edge_detection=Edge.BOTH,
                                         event_clock=Clock.MONOTONIC, bias=Bias.DISABLED)}
            with gpiod.request_lines('/dev/gpiochip0', consumer='guidebot-range',
                                     config=config, event_buffer_size=16) as request:
                try:
                    while not self.stop.is_set():
                        try:
                            cm = measure(request, Value.INACTIVE, Value.ACTIVE,
                                         gpiod.EdgeEvent.Type.RISING_EDGE,
                                         gpiod.EdgeEvent.Type.FALLING_EDGE)
                            self._publish(cm, None)
                        except (TimeoutError, ValueError) as error:
                            self._publish(None, str(error))
                        self.stop.wait(0.3)
                finally:
                    request.set_value(TRIG, Value.INACTIVE)
        except Exception as error:
            self._publish(None, str(error))

    def close(self):
        self.stop.set()
        self.thread.join(timeout=2)
        if self.thread.is_alive():
            raise RuntimeError('Range worker did not stop.')
