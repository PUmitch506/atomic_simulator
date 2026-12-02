
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

from source import OscillatingCharge


class AtomAnimation:
    def __init__(self, source, atom, field):
        self.source = source
        self.atom = atom
        self.field = field

        self.fig = plt.figure()
        self.ax = self.fig.add_subplot(111, projection="3d")

        self.ax.set_xlabel("X (m)")
        self.ax.set_ylabel("Y (m)")
        self.ax.set_zlabel("Z (m)")

        self.ax.set_title("Oscillating Charge and Atom")

    def set_axes(self, limits):
        self.ax.set_xlim(limits[0])
        self.ax.set_ylim(limits[1])
        self.ax.set_zlim(limits[2])

        self.ax.set_box_aspect((1, 1, 1))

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

    def draw_electric_field(self, t):
        E = self.field.electric_field(t)

        position = self.atom.position

        self.electric_arrow = self.ax.quiver(
        position[0], position[1], position[2],
        E[0], E[1], E[2],
        color="green",
        label="Electric field"
        )

    def draw_scene(self):
        self.draw_source()
        self.draw_atom()
        self.draw_electric_field(0)

    def show(self):
        self.draw_scene()

        self.set_axes([
            (-5, 5),
            (-5, 5),
            (-5, 5)
        ])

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
