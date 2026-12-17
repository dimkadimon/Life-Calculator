from life import *
from fast import evolve
from devices import *

objs0 = components(SS0, reach=1)
objs1 = components(SS1, reach=1)
print("state0 objects:", sorted((bbox(o), len(o)) for o in objs0))
print("state1 objects:", sorted((bbox(o), len(o)) for o in objs1))
state_block0 = SS0 - SS1
state_block1 = SS1 - SS0
print("state block 0:", sorted(state_block0), " state block 1:", sorted(state_block1))
cats = [o for o in objs0 if not (o & state_block0)]

def cycle_ok(s0, verbose=False):
    """Does s0 behave as a toggle with carry: G+s0 -> s1 (no glider), G+s1 -> s0 + 1 glider?"""
    a = evolve(s0 | SS_IN, 200)
    if a is None: return None
    gl = [c for c in components(a) if glider_info(c)]
    s1 = a - frozenset().union(*gl) if gl else a
    if s1 == s0 or evolve(s1, 2) != s1: return None
    b = evolve(s1 | SS_IN, 200)
    if b is None: return None
    gl2 = [c for c in components(b) if glider_info(c)]
    rest = b - frozenset().union(*gl2) if gl2 else b
    if rest != s0: return None
    return s1, [glider_info(c) for c in gl], [glider_info(c) for c in gl2]

print("full device:", cycle_ok(SS0)[1:])
for o in cats:
    s = SS0 - o
    a = evolve(s | SS_IN, 200)
    r = cycle_ok(s)
    # what happens in each phase without this catalyst
    ph1 = evolve((SS0 - o) | SS_IN, 300)
    ph2 = evolve((SS1 - o) | SS_IN, 300)
    def desc(p, expect):
        if p is None: return "escapes grid"
        gl = [glider_info(c) for c in components(p) if glider_info(c)]
        ok = (p - frozenset().union(*[c for c in components(p) if glider_info(c)]) if gl else p) == expect
        return f"pop={len(p)} gliders={gl} clean={ok}"
    print(bbox(o), len(o), "| phase A (0->1):", desc(ph1, SS1 - o), "| phase B (1->0):", desc(ph2, SS0 - o))
