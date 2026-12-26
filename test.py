from atomic_species import Hydrogen
from interaction import AtomFieldInteraction
from atom import Atom
from field import ElectromagneticField
import numpy as np

hydrogen = Hydrogen()
atom = Atom(hydrogen, [0, 0, 0])

# Temporary source for testing
class TestSource:
    def __init__(self):
        self.q = 1.602176634e-19  # Charge in coulombs

    def position(self, t):
        return [1e-9, 0, 0]

    def velocity(self, t):
        return [0, 0, 0]

    def acceleration(self, t):
        return [0, 0, 0]
    def position(self, t):
        return [1e-9, 0, 0]

    def velocity(self, t):
        return [0, 0, 0]

    def acceleration(self, t):
        return [0, 0, 0]

source = TestSource()

field = ElectromagneticField(
    source=source,
    observation_point=atom.position
)

interaction = AtomFieldInteraction(atom, field)

print("Ground energy (J):", interaction.E_ground)
print("Excited energy (J):", interaction.E_excited)
print("Transition dipole (C m):", interaction.transition_dipole)
print("Unperturbed Hamiltonian (J):")
print(interaction.unperturbed_hamiltonian())

H = interaction.hamiltonian(0)

print("Full Hamiltonian:")
print(H)

print("Hermitian:", np.allclose(H, H.conj().T))
print("Finite:", np.all(np.isfinite(H)))