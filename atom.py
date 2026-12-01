import numpy as np

h_bar = 1.054571817e-34

class Atom:

    def __init__(self, position, E_ground, E_excited):

        # Position (3D vector, meters)
        self.position = np.array(position, dtype=float)

        # Initially stationary
        self.velocity = np.zeros(3)
        self.acceleration = np.zeros(3)

        # Energy levels (Joules)
        self.E_ground = E_ground
        self.E_excited = E_excited

        # Atomic transition angular frequency (rad/s)
        self.omega_0 = (E_excited - E_ground) / h_bar

    @property
    def transition_energy(self):
        return self.E_excited - self.E_ground