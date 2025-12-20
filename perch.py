import pybullet as p
import time
import numpy as np
from base_env import BaseDroneEnv


class PerchEnv(BaseDroneEnv):
    """
    Static perch (branch).
    """

    def __init__(self, urdf_path, gui=True):
        super().__init__(urdf_path, gui=gui)
        self._spawn_perch()

    def _spawn_perch(self):
        shape = p.createCollisionShape(
            p.GEOM_CYLINDER,
            radius=0.04,
            height=1.0
        )

        p.createMultiBody(
            baseMass=0,
            baseCollisionShapeIndex=shape,
            basePosition=[2, 0, 2],
            baseOrientation=p.getQuaternionFromEuler([1.57, 0, 0])
        )


if __name__ == "__main__":
    env = PerchEnv("claws.urdf")
    while True:
        env.step()
