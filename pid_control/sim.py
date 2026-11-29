from __future__ import annotations

from .plant import ThermalPlant


def simulate(pid, setpoint=50.0, duration=900, dt=1.0, plant=None):
    """Return a list of (time, temperature, output)."""
    plant = plant or ThermalPlant()
    temp, rows, t = plant.temp, [], 0.0
    while t < duration:
        u = pid.update(setpoint, temp, dt)
        temp = plant.step(u, dt)
        t += dt
        rows.append((t, temp, u))
    return rows


def metrics(rows, setpoint, band=0.02):
    """Overshoot (degrees above setpoint), settling time (s) and final error."""
    peak = max(r[1] for r in rows)
    settle = None
    for t, temp, _ in reversed(rows):
        if abs(temp - setpoint) > band * setpoint:
            break
        settle = t
    return {"overshoot": max(0.0, peak - setpoint), "settling_time": settle,
            "final_error": setpoint - rows[-1][1]}
