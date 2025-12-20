import pybullet as p
import time
import numpy as np
from base_env import BaseDroneEnv


class ObstacleEnv(BaseDroneEnv):
    """
    Drone spawns with spread-out vertical cuboid obstacles.
    """

    def __init__(self, urdf_path, gui=True):
        super().__init__(urdf_path, gui=gui)
        self._spawn_obstacles()

    def _spawn_obstacles(self):
        # Tall cuboid pillar
        pillar_shape = p.createCollisionShape(
            p.GEOM_BOX,
            halfExtents=[0.15, 0.15, 1.5]
        )

        num_obstacles = 6
        start_x = 2.0
        spacing = 1.2
        y_range = 3.0  # how spread out sideways

        for i in range(num_obstacles):
            x = start_x + i * spacing + np.random.uniform(-0.2, 0.2)
            y = np.random.uniform(-y_range, y_range)
            z = 1.5  # half height

            p.createMultiBody(
                baseMass=0,
                baseCollisionShapeIndex=pillar_shape,
                basePosition=[x, y, z]
            )


if __name__ == "__main__":
    env = ObstacleEnv("claws.urdf")
    while True:
        env.step()
