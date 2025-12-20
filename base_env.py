import pybullet as p
import pybullet_data
import time
import numpy as np


class BaseDroneEnv:
    """
    Base environment:
    - Spawns drone
    - Flat ground
    - Gravity + physics only
    """

    def __init__(
        self,
        urdf_path,
        gui=True,
        sim_freq=240,
        init_position=(0, 0, 2.0),
        init_orientation=(0, 0, 0)
    ):
        self.urdf_path = urdf_path
        self.gui = gui
        self.dt = 1.0 / sim_freq

        self._connect()
        self._reset_world(init_position, init_orientation)

    def _connect(self):
        p.connect(p.GUI if self.gui else p.DIRECT)
        p.setAdditionalSearchPath(pybullet_data.getDataPath())
        p.setTimeStep(self.dt)
        p.setGravity(0, 0, -9.81)

    def _reset_world(self, pos, orn):
        p.resetSimulation()
        p.setGravity(0, 0, -9.81)

        p.loadURDF("plane.urdf")

        self.drone_id = p.loadURDF(
            self.urdf_path,
            pos,
            p.getQuaternionFromEuler(orn),
            useFixedBase=False
        )

    def step(self):
        p.stepSimulation()
        if self.gui:
            time.sleep(self.dt)


if __name__ == "__main__":
    env = BaseDroneEnv("claws.urdf")
    while True:
        env.step()
