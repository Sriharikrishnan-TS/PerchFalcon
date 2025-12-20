import pybullet as p
import time
import numpy as np
from base_env import BaseDroneEnv


class PointToPointEnv(BaseDroneEnv):
    """
    Drone spawns + target point visualized.
    No logic to reach target yet.
    """

    def __init__(
        self,
        urdf_path,
        target_position=(2, 0, 2),
        gui=True
    ):
        self.target_position = target_position
        super().__init__(urdf_path, gui=gui)

        self._spawn_target()

    def _spawn_target(self):
        self.target_id = p.createVisualShape(
            p.GEOM_SPHERE,
            radius=0.1,
            rgbaColor=[1, 0, 0, 1]
        )
        p.createMultiBody(
            baseMass=0,
            baseVisualShapeIndex=self.target_id,
            basePosition=self.target_position
        )


if __name__ == "__main__":
    env = PointToPointEnv("claws.urdf")
    while True:
        env.step()
