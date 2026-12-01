
import numpy as np
from scipy.integrate import solve_ivp

hbar = 1.054571817e-34  # Reduced Planck constant (J s)


class QuantumDynamics:

    def __init__(self, atom, interaction):

        self.atom = atom
        self.interaction = interaction

        # Initial state: entirely in the ground state
        self.state = np.array([1.0 + 0j, 0.0 + 0j])

    def hamiltonian(self, t):
        return self.interaction.hamiltonian(t)

    def time_derivative(self, t, state):

        H = self.hamiltonian(t)

        return -1j / hbar * (H @ state)

    def evolve(self, t_span, t_eval=None):

        solution = solve_ivp(
            fun=self.time_derivative,
            t_span=t_span,
            y0=self.state,
            t_eval=t_eval,
            method="DOP853",
            rtol=1e-9,
            atol=1e-11
        )

        if not solution.success:
            raise RuntimeError(solution.message)

        self.state = solution.y[:, -1]

        return solution

    @staticmethod
    def populations(states):

        ground_population = np.abs(states[0])**2
        excited_population = np.abs(states[1])**2

        return ground_population, excited_population
