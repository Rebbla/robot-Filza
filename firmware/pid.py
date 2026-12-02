"""Kontroler PID sederhana untuk robot."""


class PIDController:
    """Kontroler PID diskret: u = Kp*e + Ki*integral(e) + Kd*de/dt."""

    def __init__(self, kp=1.2, ki=0.4, kd=0.05):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.integral = 0.0
        self.prev_error = 0.0

    def compute(self, setpoint, measurement, dt):
        """Hitung keluaran kontrol untuk satu langkah waktu dt (detik)."""
        if dt <= 0:
            raise ValueError("dt harus > 0")
        error = setpoint - measurement
        self.integral += error * dt
        derivative = (error - self.prev_error) / dt
        self.prev_error = error
        return self.kp * error + self.ki * self.integral + self.kd * derivative

    def reset(self):
        """Reset state internal kontroler."""
        self.integral = 0.0
        self.prev_error = 0.0
