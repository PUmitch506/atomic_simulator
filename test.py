from atomic_species import Hydrogen
from interaction import AtomFieldInteraction
from atom import Atom
from field import ElectromagneticField
from source import OscillatingCharge
from dynamics import QuantumDynamics
import numpy as np
import matplotlib.pyplot as plt

hydrogen = Hydrogen()
atom = Atom(hydrogen, [0, 0, 0])

omega_0 = hydrogen.get_omega_0(hydrogen.ground_state, hydrogen.excited_state)

# Temporary source for testing
source = OscillatingCharge(
    q=1.602176634e-19,
    r0=[0, 0, 1e-8],
    A=[0, 0, 1e-10],
    omega=omega_0,
    phi=0
)

field = ElectromagneticField(
    source=source,
    observation_point=atom.position
)

interaction = AtomFieldInteraction(atom, field)
dynamics = QuantumDynamics(atom, interaction)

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

times = np.linspace(0, 2e-15, 1000)

electric_fields = np.array([field.electric_field(t) for t in times])

print("Source type:", type(field.source).__name__)
print("Source frequency:", field.source.omega)
print("Source position at t=0:", field.source.position(0))
print("Source position at t=1e-16:", field.source.position(1e-16))
print("Source position at t=2e-15:", field.source.position(2e-15))

plt.plot(times, electric_fields[:, 2])
plt.xlabel("Time (s)")
plt.ylabel("Electric Field Ez (V/m)")
plt.title("Electric Field at Atom Position Over Time")
plt.show()