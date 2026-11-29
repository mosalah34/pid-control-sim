import pytest
from pid_control import PID, ThermalPlant, simulate, metrics


def test_output_clamped():
    p = PID(100, out_min=0, out_max=1)
    assert p.update(50, 0, 1) == 1
    assert p.update(0, 50, 1) == 0


def test_bad_args():
    with pytest.raises(ValueError):
        PID(1, out_min=1, out_max=1)
    with pytest.raises(ValueError):
        PID(1).update(1, 0, 0)


def test_no_derivative_kick_on_setpoint_change():
    p = PID(0, 0, 10)
    p.update(0, 5, 1)
    assert p.update(100, 5, 1) == 0


def test_antiwindup_integral_stays_bounded():
    p = PID(1, 1, out_max=1)
    for _ in range(1000):
        p.update(100, 0, 1)
    assert p.integral < 5


def test_plant_steady_state():
    pl = ThermalPlant(ambient=20, gain=60, tau=50)
    for _ in range(2000):
        pl.step(0.5, 1)
    assert pl.temp == pytest.approx(50, abs=0.01)


def test_p_only_has_steady_state_error_pi_removes_it():
    p_m = metrics(simulate(PID(0.5)), 50)
    pi_m = metrics(simulate(PID(0.5, 0.01), duration=1500), 50)
    assert p_m["final_error"] > 0.5
    assert abs(pi_m["final_error"]) < 0.5


def test_pid_settles():
    m = metrics(simulate(PID(0.5, 0.01, 5.0), duration=1500), 50)
    assert m["settling_time"] is not None
