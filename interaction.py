
import numpy as np

hbar = 1.054571817e-34


class AtomFieldInteraction:
    def __init__(self, atom, field):
        self.atom = atom
        self.field = field

        self.ground_state = atom.species.ground_state
        self.excited_state = atom.species.excited_state

        # Retrieve energies and convert eV to joules
        e = 1.602176634e-19

        self.E_ground = atom.species.energy_levels[self.ground_state] * e
        self.E_excited = atom.species.energy_levels[self.excited_state] * e

        # Retrieve the transition dipole
        self.transition_dipole = np.asarray(
            atom.species.transition_dipoles[
                (self.ground_state, self.excited_state)
            ],
            dtype=complex
        )

        if self.transition_dipole.shape != (3,):
            raise ValueError("Transition dipole must have shape (3,)")

        # No diagonal electric dipole moments for this initial model
        self.diagonal_electric_dipoles = np.zeros((2, 3))

        # Magnetic interaction is excluded from the initial experiment
        self.transition_magnetic_dipole = np.zeros(3, dtype=complex)
        self.diagonal_magnetic_dipoles = np.zeros((2, 3))

    def unperturbed_hamiltonian(self):
        return np.diag([
            0.0,
            self.E_excited - self.E_ground
        ]).astype(complex)

    @staticmethod
    def dipole_hamiltonian(transition_moment, diagonal_moments, field):
        coupling = -np.dot(transition_moment, field)
        diagonal = -diagonal_moments @ field

        return np.array([
            [diagonal[0], coupling],
            [np.conjugate(coupling), diagonal[1]]
        ], dtype=complex)

    def electric_interaction_hamiltonian(self, t):
        E = self.field.electric_field(t)

        return self.dipole_hamiltonian(
            self.transition_dipole,
            self.diagonal_electric_dipoles,
            E
        )

    def magnetic_interaction_hamiltonian(self, t):
        B = self.field.magnetic_field(t)

        return self.dipole_hamiltonian(
            self.transition_magnetic_dipole,
            self.diagonal_magnetic_dipoles,
            B
        )

    def hamiltonian(self, t):
        return (
            self.unperturbed_hamiltonian()
            + self.electric_interaction_hamiltonian(t)
            + self.magnetic_interaction_hamiltonian(t)
        )
