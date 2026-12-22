from typing import Any


class PIDController:
    def __init__(self, kp: float, ki: float, kd: float) -> None:
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.prev_error = 0.0
        self.integral = 0.0

    def reset(self) -> None:
        self._integral = 0.0
        self._prev_error = 0.0

    def _compute(self, error: float) -> float:
        self.integral += error

        P = self.kp * error
        I = self.ki * self.integral
        D = self.kd * (error - self.prev_error)

        # update
        self.prev_error = error
        
        return P + I + D

class CartPoleController:
    def __init__(self) -> None:
        self.desired_angle = 0.0
        self.angle_pd = PIDController(kp=1.0, ki=0.0, kd=1.0) # Using a PD controller

    def next_action(self, obs: Any) -> int:
        angle = float(obs[2])
        error = self.desired_angle - angle
        return 1 if self.angle_pd._compute(error) < 0 else 0
