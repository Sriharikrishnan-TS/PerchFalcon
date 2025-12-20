import pybullet as p
import pybullet_data
import numpy as np
import time


class RoughTerrainEnv:
    """
    PyBullet environment for a drone flying over rough / uneven terrain.
    This environment only defines physics and terrain.
    NO control, PID, or RL logic is implemented here.
    """

    def __init__(
        self,
        urdf_path,
        gui=True,
        sim_freq=240,
        gravity=-9.81,
        init_position=(0, 0, 1.5),
        init_orientation=(0, 0, 0),
        terrain_size=64,
        terrain_scale=0.15,
        terrain_height_range=(0.0, 1.7),
        terrain_smoothness=1.0
    ):
        """
        Parameters
        ----------
        urdf_path : str
            Path to the drone URDF.
        gui : bool
            GUI or DIRECT mode.
        sim_freq : int
            Simulation frequency in Hz.
        gravity : float
            Gravity acceleration (m/s^2).
        init_position : tuple
            Initial drone position.
        init_orientation : tuple
            Initial drone orientation (rpy).
        terrain_size : int
            Heightfield grid size (NxN).
        terrain_scale : float
            Horizontal scale of terrain (meters per cell).
        terrain_height_range : tuple
            (min_height, max_height) of terrain.
        terrain_smoothness : float
            Controls terrain roughness (higher = smoother).
        """

        self.urdf_path = urdf_path
        self.gui = gui
        self.sim_freq = sim_freq
        self.dt = 1.0 / sim_freq
        self.gravity = gravity

        self.init_position = init_position
        self.init_orientation = init_orientation

        self.terrain_size = terrain_size
        self.terrain_scale = terrain_scale
        self.terrain_height_range = terrain_height_range
        self.terrain_smoothness = terrain_smoothness

        self._connect()
        self.reset()


    def _connect(self):
        p.connect(p.GUI if self.gui else p.DIRECT)
        p.setAdditionalSearchPath(pybullet_data.getDataPath())
        p.setTimeStep(self.dt)
        p.setGravity(0, 0, self.gravity)

    def reset(self):
        """
        Reset simulation, generate terrain, and spawn drone.
        """
        p.resetSimulation()
        p.setGravity(0, 0, self.gravity)

        self._create_terrain()
        self._spawn_drone()


    def _create_terrain(self):
        """
        Create uneven terrain using a heightfield.
        """
        n = self.terrain_size

        heights = np.random.uniform(
            self.terrain_height_range[0],
            self.terrain_height_range[1],
            size=(n, n)
        )

        # Optional smoothing
        if self.terrain_smoothness > 1.0:
            for _ in range(int(self.terrain_smoothness)):
                heights = (
                    np.roll(heights, 1, axis=0) +
                    np.roll(heights, -1, axis=0) +
                    np.roll(heights, 1, axis=1) +
                    np.roll(heights, -1, axis=1) +
                    heights
                ) / 5.0

        self.terrain_shape = p.createCollisionShape(
            shapeType=p.GEOM_HEIGHTFIELD,
            meshScale=[
                self.terrain_scale,
                self.terrain_scale,
                1.0
            ],
            heightfieldData=heights.flatten().tolist(),
            numHeightfieldRows=n,
            numHeightfieldColumns=n
        )

        self.terrain_body = p.createMultiBody(
            baseMass=0,
            baseCollisionShapeIndex=self.terrain_shape
        )


    def _spawn_drone(self):
        self.drone_id = p.loadURDF(
            self.urdf_path,
            self.init_position,
            p.getQuaternionFromEuler(self.init_orientation),
            useFixedBase=False
        )


    def step(self):
        p.stepSimulation()
        if self.gui:
            time.sleep(self.dt)


    def get_state(self):
        pos, orn = p.getBasePositionAndOrientation(self.drone_id)
        vel, ang_vel = p.getBaseVelocity(self.drone_id)
        rpy = p.getEulerFromQuaternion(orn)

        return {
            "position": np.array(pos),
            "orientation_rpy": np.array(rpy),
            "linear_velocity": np.array(vel),
            "angular_velocity": np.array(ang_vel),
        }

    def close(self):
        p.disconnect()

if __name__ == "__main__":
    env = RoughTerrainEnv(
        urdf_path="claws.urdf",
        gui=True,
        terrain_height_range=(0.0, 0.4),
        terrain_smoothness=3
    )

    for _ in range(5000):
        env.step()
