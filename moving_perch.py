import pybullet as p
import pybullet_data
import numpy as np
import time


class MovingPerchEnv:
    """
    Drone spawns + horizontal moving perch (branch).
    No control logic.
    """

    def __init__(
        self,
        urdf_path,
        gui=True,
        sim_freq=240
    ):
        self.urdf_path = urdf_path
        self.gui = gui
        self.dt = 1.0 / sim_freq
        self.t = 0.0

        self._connect()
        self._reset()

    # -----------------------------
    # PyBullet setup
    # -----------------------------
    def _connect(self):
        p.connect(p.GUI if self.gui else p.DIRECT)
        p.setAdditionalSearchPath(pybullet_data.getDataPath())
        p.setTimeStep(self.dt)
        p.setGravity(0, 0, -9.81)

    def _reset(self):
        p.resetSimulation()
        p.setGravity(0, 0, -9.81)

        # Ground
        p.loadURDF("plane.urdf")

        # Drone
        self.drone_id = p.loadURDF(
            self.urdf_path,
            [0, 0, 2.5],
            p.getQuaternionFromEuler([0, 0, 0]),
            useFixedBase=False
        )

        # Create horizontal perch
        self._create_perch()

    # -----------------------------
    # Horizontal perch
    # -----------------------------
    def _create_perch(self):
        self.perch_shape = p.createCollisionShape(
            p.GEOM_CYLINDER,
            radius=0.04,
            height=1.0
        )

        # 🔑 Rotate cylinder 90° around Y → horizontal along X
        self.perch_orientation = p.getQuaternionFromEuler(
            [1.57, 0, 0]
        )

        self.perch_id = p.createMultiBody(
            baseMass=0,
            baseCollisionShapeIndex=self.perch_shape,
            basePosition=[1.5, 0, 2.0],
            baseOrientation=self.perch_orientation
        )

    # -----------------------------
    # Simulation step
    # -----------------------------
    def step(self):
        # Simple oscillating motion (sideways)
        new_pos = [
            1.5,
            0.3 * np.sin(self.t),
            2.0
        ]

        p.resetBasePositionAndOrientation(
            self.perch_id,
            new_pos,
            self.perch_orientation   # IMPORTANT: keep orientation
        )

        self.t += self.dt
        p.stepSimulation()

        if self.gui:
            time.sleep(self.dt)


# -----------------------------
# Run directly
# -----------------------------
if __name__ == "__main__":
    env = MovingPerchEnv(
        urdf_path="claws.urdf",
        gui=True
    )

    while True:
        env.step()
