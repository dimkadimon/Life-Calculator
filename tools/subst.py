"""Search 1: try to replace each catalyst of the CC semi-Snark by a smaller object."""
import sys, time
from life import *
from lib import *
from devices import *

objs = components(SS0, reach=1)
state_block = SS0 - SS1
cats = sorted((o for o in objs if not (o & state_block)), key=bbox)
X0, Y0, X1, Y1 = bbox(SS0)
G = [SS_IN, step(SS_IN)]
assert toggle_test(SS0, G[0])
t0 = time.time()
found = []
for ci, cat in enumerate(cats):
    base = SS0 - cat
    forbid = halo(base, 1)
    cx0, cy0, cx1, cy1 = bbox(cat)
    tried = 0
    for name, orients in LIB.items():
        for oi, o in enumerate(orients):
            if len(o) > len(cat): continue
            _, _, w, h = bbox(o)
            for dx in range(cx0 - 9, cx1 + 9):
                for dy in range(cy0 - 9, cy1 + 9):
                    c = shift(o, dx, dy)
                    if c == cat or (c & forbid): continue
                    s0 = base | c
                    for par in ((0, 1) if name == "blinker" else (0,)):
                        tried += 1
                        r = toggle_test(s0, G[par])
                        if r:
                            found.append((ci, name, oi, dx, dy, par, len(s0), r[1]))
                            print("HIT replace", bbox(cat), len(cat), "by", name, oi, (dx, dy), "parity", par, "pop", len(s0), r[1], flush=True)
    print(f"catalyst {ci} {bbox(cat)}: tried {tried}  ({time.time()-t0:.0f}s)", flush=True)
