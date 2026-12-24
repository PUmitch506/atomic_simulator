import numpy as np

h_bar = 1.054571817e-34

class Atom:
    def __init__(self, species, position):
        self.species = species

        self.position = np.array(position, dtype=float)
        self.velocity = np.zeros(3)
        self.acceleration = np.zeros(3)

        # Initial quantum state: ground state, spin up
        self.state = (1, 0, 0, 0.5)

    @property
    def energy(self):
        return self.species.energy_levels[self.state]