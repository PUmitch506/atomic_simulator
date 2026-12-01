
import numpy as np
from interaction import AtomFieldInteraction

class TestAtom:
    E_ground = 0.0
    E_excited = 2.0

class TestField:
    def electric_field(self, t):
        return np.array([1.0, 0.0, 0.0])

    def magnetic_field(self, t):
        return np.array([0.0, 1.0, 0.0])


atom = TestAtom()
field = TestField()

interaction = AtomFieldInteraction(
    atom=atom,
    field=field,
    transition_dipole=[1.0, 0.0, 0.0],
    transition_magnetic_dipole=[0.0, 2.0, 0.0]
)

H0 = interaction.unperturbed_hamiltonian()
HE = interaction.electric_interaction_hamiltonian(0)
HB = interaction.magnetic_interaction_hamiltonian(0)
H = interaction.hamiltonian(0)

print("Unperturbed Hamiltonian:\n", H0)
print("Electric interaction:\n", HE)
print("Magnetic interaction:\n", HB)
print("Total Hamiltonian:\n", H)

# Check Hermiticity
assert np.allclose(H, H.conj().T)

# Check that the total is the sum of its components
assert np.allclose(H, H0 + HE + HB)

print("All tests passed!")
