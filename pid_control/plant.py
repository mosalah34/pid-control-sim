"""First-order thermal model: a heater warms a mass that loses heat to the room.

dT/dt = (gain * u - (T - ambient)) / tau

The parameters are made up for the demo and do not describe any real device.
"""
from __future__ import annotations


class ThermalPlant:
    def __init__(self, ambient=20.0, gain=60.0, tau=120.0, temp=None):
        if tau <= 0:
            raise ValueError("tau must be positive")
        self.ambient, self.gain, self.tau = ambient, gain, tau
        self.temp = ambient if temp is None else temp

    def step(self, u, dt):
        u = min(1.0, max(0.0, u))
        self.temp += dt * (self.gain * u - (self.temp - self.ambient)) / self.tau
        return self.temp
