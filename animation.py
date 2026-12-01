
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

from source import OscillatingCharge


class AtomAnimation:
    def __init__(self, source, atom):
        self.source = source
        self.atom = atom

        self.fig = plt.figure()
        self.ax = self.fig.add_subplot(111, projection="3d")

        self.ax.set_xlabel("X (m)")
        self.ax.set_ylabel("Y (m)")
        self.ax.set_zlabel("Z (m)")

        self.ax.set_title("Oscillating Charge and Atom")

    def draw_source(self):
        # Calculate the source trajectory
        positions = np.array([
            self.source.position(t)
            for t in np.linspace(0, 2 * np.pi / self.source.omega, 200)
        ])

        # Draw trajectory
        self.ax.plot(
            positions[:, 0],
            positions[:, 1],
            positions[:, 2],
            linestyle="--",
            label="Trajectory"
        )

        # Draw source at its initial position
        initial_position = self.source.position(0)

        self.charge_point = self.ax.scatter(
            initial_position[0],
            initial_position[1],
            initial_position[2],
            color="red",
            s=80,
            label="Source charge"
        )

    def draw_atom(self):
        position = self.atom.position

        self.atom_point = self.ax.scatter(
            position[0],
            position[1],
            position[2],
            color="blue",
            s=120,
            marker="o",
            label="Atom"
        )

        # Set equal axis scaling
        self.ax.set_box_aspect((1, 1, 1))

        self.ax.legend()

    def draw_scene(self):
        self.draw_source()
        self.draw_atom()

    def show(self):
        self.draw_scene()

        self.animation = FuncAnimation(
            self.fig,
            self.update,
            frames=300,
            interval=50,
            blit=False
        )

        plt.show()

    def update(self, frame):
        t = frame / 30

        position = self.source.position(t)

        self.charge_point._offsets3d = (
            [position[0]],
            [position[1]],
            [position[2]]
        )

        return self.charge_point
