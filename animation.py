
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.lines import Line2D

from source import OscillatingCharge
from field import ElectromagneticField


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

        display_scale = 1e-9

        self.electric_arrow = self.ax.quiver(
        position[0], position[1], position[2],
        E[0] * display_scale, E[1] * display_scale, E[2] * display_scale,
        color="green",
        label="Electric field"
        )

    def draw_magnetic_field(self, t):
        B = self.field.magnetic_field(t)

        position = self.atom.position

        display_scale = 1e8

        self.magnetic_arrow = self.ax.quiver(
            position[0], position[1], position[2],
            B[0] * display_scale,
            B[1] * display_scale,
            B[2] * display_scale,
            color="purple",
            label="Magnetic field"
        )

    def draw_scene(self):
        self.draw_source()
        self.draw_atom()

        self.electric_arrow = None
        self.magnetic_arrow = None

        self.draw_electric_field(0)
        self.draw_magnetic_field(0)

        legend_elements = [
        Line2D([0], [0], color="red", marker="o",
               linestyle="None", label="Oscillating Charge"),
        Line2D([0], [0], color="blue", marker="o",
               linestyle="None", label="Atom"),
        Line2D([0], [0], color="green", linewidth=2,
               label="Electric Field"),
        Line2D([0], [0], color="purple", linewidth=2,
               label="Magnetic Field")
    ]

        self.ax.legend(handles=legend_elements)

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

        # Update source position
        position = self.source.position(t)

        self.charge_point._offsets3d = (
            [position[0]],
            [position[1]],
            [position[2]]
        )

        # Remove previous electric field arrow
        if self.electric_arrow is not None:
            self.electric_arrow.remove()

        # Calculate and draw the new electric field
        self.draw_electric_field(t)

        # Remove previous magnetic field arrow
        if self.magnetic_arrow is not None:
            self.magnetic_arrow.remove()

        # Calculate and draw the new magnetic field
        self.draw_magnetic_field(t)
