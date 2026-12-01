
import numpy as np

hbar = 1.054571817e-34


class AtomFieldInteraction:
    def __init__(
        self,
        atom,
        field,
        transition_dipole,
        transition_magnetic_dipole=None,
        diagonal_electric_dipoles=None,
        diagonal_magnetic_dipoles=None
    ):
        self.atom = atom
        self.field = field

        # Electric dipole matrix elements
        self.transition_dipole = np.asarray(
            transition_dipole, dtype=complex
        )
        if self.transition_dipole.shape != (3,):
            raise ValueError(
            "transition_dipole must have shape (3,)"
            )
        if not np.all(np.isfinite(self.transition_dipole)):
            raise ValueError("transition_dipole must contain finite values")
        #
        # Need to implement checks for diagonal electric dipoles and magnetic dipoles as well
        #
        if diagonal_electric_dipoles is None:
            diagonal_electric_dipoles = np.zeros((2, 3))

        self.diagonal_electric_dipoles = np.asarray(
            diagonal_electric_dipoles, dtype=float
        )
        if self.diagonal_electric_dipoles.shape != (2, 3):
            raise ValueError(
            "diagonal_electric_dipoles must have shape (2, 3)"
            )
        if not np.all(np.isfinite(self.diagonal_electric_dipoles)):
            raise ValueError("diagonal_electric_dipoles must contain finite values")

        # Total magnetic dipole matrix elements:
        # orbital + electron spin + nuclear spin
        if transition_magnetic_dipole is None:
            transition_magnetic_dipole = np.zeros(3)

        self.transition_magnetic_dipole = np.asarray(
            transition_magnetic_dipole, dtype=complex
        )
        if self.transition_magnetic_dipole.shape != (3,):
            raise ValueError(
            "transition_magnetic_dipole must have shape (3,)"
            )
        if not np.all(np.isfinite(self.transition_magnetic_dipole)):
            raise ValueError("transition_magnetic_dipole must contain finite values")

        if diagonal_magnetic_dipoles is None:
            diagonal_magnetic_dipoles = np.zeros((2, 3))

        self.diagonal_magnetic_dipoles = np.asarray(
            diagonal_magnetic_dipoles, dtype=float
        )
        if self.diagonal_magnetic_dipoles.shape != (2, 3):
            raise ValueError(
            "diagonal_magnetic_dipoles must have shape (2, 3)"
            )
        if not np.all(np.isfinite(self.diagonal_magnetic_dipoles)):
            raise ValueError("diagonal_magnetic_dipoles must contain finite values")

    def unperturbed_hamiltonian(self):
        return np.diag([
            self.atom.E_ground,
            self.atom.E_excited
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
