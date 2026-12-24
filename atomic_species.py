class AtomicSpecies:
    def __init__(self, name, mass, nuclear_charge):
        self.name = name
        self.mass = mass
        self.nuclear_charge = nuclear_charge

        self.energy_levels = {}
        self.transition_dipoles = {}
        self.magnetic_moments = {}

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
        
        # to be filled with actual values for transition dipoles and magnetic moments later
        self.transition_dipoles = {}
        self.magnetic_moments = {}
