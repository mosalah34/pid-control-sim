# pid-control-sim

A small, dependency-free Python PID controller with anti-windup, plus a simulated first-order thermal plant so you can see what each term does before tuning real hardware.

## The controller

`PID(kp, ki, kd, out_min=0, out_max=1)` with `update(setpoint, measurement, dt)`.

- Output is clamped to `[out_min, out_max]`.
- Derivative acts on the measurement, so changing the setpoint does not cause an output spike.
- Anti-windup: the integral stops growing while the output is saturated in the direction of the error.

## Run the demo

```bash
python -m pid_control.cli
```

Simulated heater, 20 C ambient, target 50 C, 900 s:

```
P only  overshoot 0.00  settling 87s  final error 0.97
PI      overshoot 0.00  settling 83s  final error 0.00
PID     overshoot 0.12  settling 175s  final error 0.13
```

What it shows: P alone leaves a steady-state error, adding I removes it, and the derivative term here only adds a little overshoot and a slower settle because this plant is a simple first-order lag and has no need for it. Gains are not tuned; they are examples.

## Important

The plant parameters are made up. This is a simulation, not a model of any real heater, and it has not been run on hardware such as an ESP32 driving a relay or MOSFET. Real systems add delay, sensor noise and nonlinearity.

## Tests

```bash
pip install pytest
pytest
```

Tests cover clamping, bad arguments, no derivative kick, bounded integral under saturation, plant steady state, and the P versus PI behaviour above.
