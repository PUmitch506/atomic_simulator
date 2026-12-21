from source import OscillatingCharge
from atom import Atom
from field import ElectromagneticField
from animation import AtomAnimation

# Create oscillating charge
source = OscillatingCharge(
    q=1.0,
    r0=[0, 0, 0],
    A=[1, 0, 0],
    omega=2.0
)

# Create atom
atom = Atom(
    position=[3, 2, 0],
    E_ground=0.0,
    E_excited=3.0e-19
)

# Create electromagnetic field at the atom
field = ElectromagneticField(
    source,
    observation_point=atom.position
)

# Create and run animation
animation = AtomAnimation(source, atom, field)
animation.show()