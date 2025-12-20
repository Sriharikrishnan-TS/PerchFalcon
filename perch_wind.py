import pybullet as p
import numpy as np
from hover_wind_env import HoverWindEnv


class PerchWindEnv(HoverWindEnv):
    """
    Perch + wind.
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
            basePosition=[1.5, 0, 2],
            baseOrientation=p.getQuaternionFromEuler([1.57, 0, 0])
        )


if __name__ == "__main__":
    env = PerchWindEnv("claws.urdf")
    while True:
        env.step()
