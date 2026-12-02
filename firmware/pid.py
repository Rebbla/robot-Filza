"""Kontroler PID sederhana untuk robot."""


class PIDController:
    """Kontroler PID diskret: u = Kp*e + Ki*integral(e) + Kd*de/dt."""

    def __init__(self, kp=1.2, ki=0.4, kd=0.05, output_limits=(None, None)):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.out_min, self.out_max = output_limits
        self.integral = 0.0
        self.prev_error = 0.0

    def compute(self, setpoint, measurement, dt):
        """Hitung keluaran kontrol untuk satu langkah waktu dt (detik)."""
        if dt <= 0:
            raise ValueError("dt harus > 0")
        error = setpoint - measurement
        derivative = (error - self.prev_error) / dt
        self.prev_error = error

        new_integral = self.integral + error * dt
        output = self.kp * error + self.ki * new_integral + self.kd * derivative

        # Anti-windup (clamping): hentikan akumulasi integral saat
        # keluaran tersaturasi dan error masih mendorong ke arah saturasi.
        if self.out_max is not None and output > self.out_max:
            if error > 0:
                new_integral = self.integral
            output = self.out_max
        elif self.out_min is not None and output < self.out_min:
            if error < 0:
                new_integral = self.integral
            output = self.out_min

        self.integral = new_integral
        return output

    def reset(self):
        """Reset state internal kontroler."""
        self.integral = 0.0
        self.prev_error = 0.0
