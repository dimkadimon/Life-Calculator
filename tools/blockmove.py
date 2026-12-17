"""Which 1- and 2-glider salvos (all gliders travelling SE) move a lone block cleanly?"""
from life import *
from lib import *
from fast import evolve

BLOCK = frozenset({(0, 0), (1, 0), (0, 1), (1, 1)})
def g_on_lane(k, back):
    # phase-0 SE glider on lane k (x - y = k), `back` diagonal steps before the block
    return glider("SE", -back + (k + 1) // 2, -back - k // 2) if k >= 0 else glider("SE", -back - (-k) // 2, -back + (-k + 1) // 2)

singles = {}
for k in range(-8, 9):
    g = g_on_lane(k, 8)
    r = evolve(BLOCK | g, 300)
    if r is not None and len(r) == 4 and evolve(r, 1) == r:
        x0, y0, _, _ = bbox(r)
        if norm(r) == BLOCK: singles[k] = (x0, y0)
print("single glider moves block by:", singles)

res = {}
for k1 in range(-7, 8):
    g1 = g_on_lane(k1, 8)
    for k2 in range(-12, 13):
        for back2 in range(8, 30):
            for ph in range(4):
                g2 = g_on_lane(k2, back2)
                for _ in range(ph): g2 = step(g2)
                if g2 & halo(g1, 2): continue
                r = evolve(BLOCK | g1 | g2, 400)
                if r is None or len(r) != 4 or evolve(r, 1) != r or norm(r) != BLOCK: continue
                x0, y0, _, _ = bbox(r)
                if (x0, y0) == (0, 0): continue
                # exclude salvos where one glider simply misses and flies away (would return None anyway)
                res.setdefault((x0, y0), []).append((k1, k2, back2, ph))
for d, v in sorted(res.items()):
    print("2 gliders move block by", d, ":", len(v), "salvos, e.g.", v[0])
