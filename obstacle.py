import pybullet as p
import time
from base_env import BaseDroneEnv


class ObstacleEnv(BaseDroneEnv):
    """
    Drone spawns with static obstacles.
    """

    def __init__(self, urdf_path, gui=True):
        super().__init__(urdf_path, gui=gui)
        self._spawn_obstacles()

    def _spawn_obstacles(self):
        for x in [1, 2, 3]:
            p.loadURDF("cube.urdf", [x+2, 0, 1])


if __name__ == "__main__":
    env = ObstacleEnv("claws.urdf")
    while True:
        env.step()
