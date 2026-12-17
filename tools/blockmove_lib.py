"""Which 1- and 2-glider salvos (all gliders travelling SE) move a lone block cleanly?"""
from life import *
from lib import *
from fast import evolve

BLOCK = frozenset({(0, 0), (1, 0), (0, 1), (1, 1)})
def g_on_lane(k, back):
    # phase-0 SE glider on lane k (x - y = k), `back` diagonal steps before the block
    return glider("SE", -back + (k + 1) // 2, -back - k // 2) if k >= 0 else glider("SE", -back - (-k) // 2, -back + (-k + 1) // 2)

