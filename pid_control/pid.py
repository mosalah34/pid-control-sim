from __future__ import annotations


class PID:
    """Discrete PID controller.

    - derivative is computed on the measurement, so setpoint changes do not kick the output
    - integral is clamped (anti-windup) and only accumulates while the output is not saturated
      in the direction of the error
    """

    def __init__(self, kp, ki=0.0, kd=0.0, out_min=0.0, out_max=1.0):
        if out_min >= out_max:
            raise ValueError("out_min must be below out_max")
        self.kp, self.ki, self.kd = kp, ki, kd
        self.out_min, self.out_max = out_min, out_max
        self.integral = 0.0
        self._last_meas = None

    def reset(self):
        self.integral = 0.0
        self._last_meas = None

    def update(self, setpoint, measurement, dt):
        if dt <= 0:
            raise ValueError("dt must be positive")
        err = setpoint - measurement
        d = 0.0
        if self._last_meas is not None:
            d = -(measurement - self._last_meas) / dt
        self._last_meas = measurement
        unsat = self.kp * err + self.ki * self.integral + self.kd * d
        out = min(self.out_max, max(self.out_min, unsat))
        saturated_same_way = (out != unsat) and ((unsat > out) == (err > 0))
        if not saturated_same_way:
            self.integral += err * dt
        return out
