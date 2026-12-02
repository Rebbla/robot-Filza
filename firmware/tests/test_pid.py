import pytest

from firmware.pid import PIDController


def test_proportional_only():
    pid = PIDController(kp=2.0, ki=0.0, kd=0.0)
    assert pid.compute(setpoint=10.0, measurement=4.0, dt=0.1) == pytest.approx(12.0)


def test_zero_error_gives_zero_output():
    pid = PIDController(kp=1.0, ki=0.5, kd=0.1)
    assert pid.compute(5.0, 5.0, 0.1) == pytest.approx(0.0)


def test_integral_accumulates():
    pid = PIDController(kp=0.0, ki=1.0, kd=0.0)
    pid.compute(1.0, 0.0, 0.5)
    out = pid.compute(1.0, 0.0, 0.5)
    assert out == pytest.approx(1.0)


def test_step_response_converges():
    pid = PIDController(kp=1.2, ki=0.4, kd=0.05)
    y, dt = 0.0, 0.01
    for _ in range(3000):
        u = pid.compute(1.0, y, dt)
        y += (u - y) * dt  # plant orde-1 sederhana
    assert y == pytest.approx(1.0, abs=0.05)


def test_invalid_dt_raises():
    with pytest.raises(ValueError):
        PIDController().compute(1.0, 0.0, 0.0)


def test_output_is_saturated():
    pid = PIDController(kp=10.0, ki=0.0, kd=0.0, output_limits=(-1.0, 1.0))
    assert pid.compute(10.0, 0.0, 0.1) == pytest.approx(1.0)
    assert pid.compute(-10.0, 0.0, 0.1) == pytest.approx(-1.0)


def test_anti_windup_stops_integral_growth():
    pid = PIDController(kp=1.0, ki=1.0, kd=0.0, output_limits=(-1.0, 1.0))
    for _ in range(1000):
        pid.compute(100.0, 0.0, 0.1)
    assert pid.integral == pytest.approx(0.0)


def test_integral_recovers_after_saturation():
    pid = PIDController(kp=1.0, ki=1.0, kd=0.0, output_limits=(-1.0, 1.0))
    for _ in range(1000):
        pid.compute(100.0, 0.0, 0.1)
    assert pid.compute(-100.0, 0.0, 0.1) == pytest.approx(-1.0)
