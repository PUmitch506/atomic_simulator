import numpy as np

e = 1.602176634e-19 # Elementary charge (C)
hbar = 1.054571817e-34


class AtomicSpecies:
    def __init__(self, name, mass, nuclear_charge):
        self.name = name
        self.mass = mass
        self.nuclear_charge = nuclear_charge

        self.energy_levels = {}
        self.transition_dipoles = {}
        self.magnetic_moments = {}

    def get_omega_0(self, lower_state, upper_state):

        E_lower = self.energy_levels[lower_state] * e
        E_upper = self.energy_levels[upper_state] * e

        return (E_upper - E_lower) / hbar

def validate_state(state):
    n, l, ml, ms = state

    if n < 1:
        raise ValueError("n must be >= 1")

    if l < 0 or l >= n:
        raise ValueError("l must satisfy 0 <= l < n")

    if abs(ml) > l:
        raise ValueError("ml must satisfy -l <= ml <= l")

    if ms not in (-0.5, 0.5):
        raise ValueError("ms must be +0.5 or -0.5")

class Hydrogen(AtomicSpecies):
    def __init__(self):
        super().__init__(name="Hydrogen", mass=1.6735575e-27, nuclear_charge=1) #mass in kg, nuclear charge in elementary charge units
        self.energy_levels = { #in eV, for simplicity, we will use the Bohr model energy levels
            (1, 0, 0, 0.5): -13.6057,   # 1s, spin up
            (1, 0, 0, -0.5): -13.6057,  # 1s, spin down

            (2, 0, 0, 0.5): -3.4014,    # 2s, spin up
            (2, 0, 0, -0.5): -3.4014,   # 2s, spin down

            (2, 1, -1, 0.5): -3.4014,   # 2p, ml=-1
            (2, 1, 0, 0.5): -3.4014,    # 2p, ml=0
            (2, 1, 1, 0.5): -3.4014,    # 2p, ml=1

            (2, 1, -1, -0.5): -3.4014,
            (2, 1, 0, -0.5): -3.4014,
            (2, 1, 1, -0.5): -3.4014
        }
        
        self.ground_state = (1, 0, 0, 0.5)
        self.excited_state = (2, 1, 0, 0.5)

        # Physical constants
        a0 = 5.29177210903e-11    # Bohr radius (m)

        # 1s <-> 2p_z electric dipole matrix element (C m)
        d = (128 * np.sqrt(2) / 243) * e * a0

        self.transition_dipoles = {
            (self.ground_state, self.excited_state): np.array([0.0, 0.0, d])
        }
