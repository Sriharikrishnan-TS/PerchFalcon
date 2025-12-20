import pybullet as p
import numpy as np
from base_env import BaseDroneEnv


class HoverWindEnv(BaseDroneEnv):
    """
    Base environment for wind disturbance.
    Drone spawns and is affected by wind.
    NO control / PID / RL.
    """

    def __init__(
        self,
        urdf_path,
        wind_strength=3.0,
        wind_direction=(1, 0, 0),
        gui=True
    ):
        self.wind_strength = wind_strength
        self.wind_direction = np.array(wind_direction, dtype=np.float32)
        self.t = 0.0

        super().__init__(urdf_path, gui=gui)

    def step(self):
        wind_force = self.wind_strength * np.sin(0.5 * self.t) * self.wind_direction

        p.applyExternalForce(
            self.drone_id,
            -1,                  # base link
            wind_force.tolist(),
            [0, 0, 0],
            p.WORLD_FRAME
        )

        self.t += self.dt
        super().step()


if __name__ == "__main__":
    env = HoverWindEnv("assets/claws.urdf")
    while True:
        env.step()
