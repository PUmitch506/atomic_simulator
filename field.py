
import numpy as np
from scipy.optimize import brentq

c = 299792458  # Speed of light in vacuum (m/s)
epsilon_0 = 8.854187817e-12  # Vacuum permittivity (F/m)


class ElectromagneticField:

    def __init__(self, source, observation_point):

        # Source charge
        self.source = source

        # Observation position (3D vector, meters)
        self.observation_point = np.array(
            observation_point, dtype=float
        )

    def emission_time(self, t): 
        #For emission time this is only a place holder estimate utilizing brentq that is
        #insufficient for more relativistic and complicated trajectories.
        def equation(t_e):
            position = self.source.position(t_e)
            R = np.linalg.norm(self.observation_point - position)

            return t_e + R / c - t

        upper_bound = t
        lower_bound = t - 2 * np.linalg.norm(
            self.observation_point - self.source.position(t)
        ) / c - 1e-9

        return brentq(equation, lower_bound, upper_bound)

    def emission_quantities(self, t):
        """Calculate quantities shared by the electric field equations."""

        t_e = self.emission_time(t)

        position = np.asarray(self.source.position(t_e), dtype=float)
        velocity = np.asarray(self.source.velocity(t_e), dtype=float)
        acceleration = np.asarray(self.source.acceleration(t_e), dtype=float)

        R_vector = self.observation_point - position
        R_magnitude = np.linalg.norm(R_vector)

        n = R_vector / R_magnitude

        beta = velocity / c
        beta_squared = np.dot(beta, beta)
        beta_dot = acceleration / c

        kappa = 1 - np.dot(n, beta)

        return (
            R_magnitude,
            n,
            beta,
            beta_squared,
            beta_dot,
            kappa
        )

    def electric_velocity_field(self, t, quantities=None):

        if quantities is None:
            quantities = self.emission_quantities(t)

        R, n, beta, beta_squared, beta_dot, kappa = quantities
        q = self.source.q

        return (
            q / (4 * np.pi * epsilon_0)
            * (1 - beta_squared)
            * (n - beta)
            / (kappa**3 * R**2)
        )


    def electric_radiation_field(self, t, quantities=None):

        if quantities is None:
            quantities = self.emission_quantities(t)

        R, n, beta, beta_squared, beta_dot, kappa = quantities
        q = self.source.q

        return (
            q / (4 * np.pi * epsilon_0 * c)
            * np.cross(n, np.cross(n - beta, beta_dot))
            / (kappa**3 * R)
        )


    def electric_field(self, t, quantities=None):

        if quantities is None:
            quantities = self.emission_quantities(t)

        R, n, beta, beta_squared, beta_dot, kappa = quantities

        return (
            self.electric_velocity_field(t, quantities)
            + self.electric_radiation_field(t, quantities)
        )

    def magnetic_field(self, t, quantities=None):

        if quantities is None:
            quantities = self.emission_quantities(t)

        R, n, beta, beta_squared, beta_dot, kappa = quantities

        E = self.electric_field(t, quantities)

        return np.cross(n, E) / c
