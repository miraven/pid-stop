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
        self.desired_position = 0.0
        self.angle_pd = PIDController(kp=50, ki=0, kd=100) # Using a PD controller
        self.position_pd = PIDController(kp=1, ki=0.0, kd=100) 

    def next_action(self, obs: Any) -> int:
        angle = float(obs[2])
        position = float(obs[0])
        angle_error = self.desired_angle - angle
        position_error = self.desired_position - position

        out = self.angle_pd._compute(angle_error) + self.position_pd._compute(position_error)
        return 1 if out < 0 else 0
