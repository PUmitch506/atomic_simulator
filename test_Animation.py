from source import OscillatingCharge
from atom import Atom
from animation import AtomAnimation

source = OscillatingCharge(
    q=1.0,
    r0=[0, 0, 0],
    A=[1, 0, 0],
    omega=2.0
)

atom = Atom(
    position=[3, 2, 0],
    E_ground=0.0,
    E_excited=3.0e-19
)

animation = AtomAnimation(source, atom)
animation.show()