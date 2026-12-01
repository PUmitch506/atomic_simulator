import numpy as np

class OscillatingCharge:

    def __init__(self, q, r0, A, omega, phi=0.0):
        self.q = q #charge (coulombs)
        self.r0 = np.array(r0, dtype=float) #equilibrium position
        self.A = np.array(A, dtype=float) #amplitude (meters)
        self.omega = omega #frequency (rad/s)
        self.phi = phi #phase shift (radians)

    def position(self, t):
        return self.r0 + self.A * np.cos(self.omega * t + self.phi)

    def velocity(self, t):
        return -self.A * self.omega * np.sin(self.omega * t + self.phi)

    def acceleration(self, t):
        return -self.A * self.omega**2 * np.cos(self.omega * t + self.phi)




