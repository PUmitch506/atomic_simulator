from source import OscillatingCharge
from animation import AtomAnimation

source = OscillatingCharge(
    q=1.0,
    r0=[0, 0, 0],
    A=[1, 0, 0],
    omega=2.0
)

animation = AtomAnimation(source)
animation.show()