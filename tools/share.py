"""Can two consecutive stages overlap (share catalysts) and still work?"""
from life import *
from lib import *
from adder import BIT0, BIT1, IN
from fast import evolve

r = evolve(BIT1 | IN, 120)
rest, gl = split_gliders(r)
out = r - rest
TR = {"flip": (1, 0, 0, -1), "rot": (0, 1, -1, 0)}   # both map SE -> NE
for name, m in TR.items():
    fin = transform(IN, *m)
    assert glider_info(fin)[0] == "NE", glider_info(fin)
    g, t = out, 120
    while glider_info(g)[1] != glider_info(fin)[1]:
        g = step(g); t += 1
    ox, oy = glider_info(g)[2] - glider_info(fin)[2], glider_info(g)[3] - glider_info(fin)[3]
    for j in range(-5, 45):
        d = (ox - j, oy + j)
        st = {b: shift(transform(B, *m), *d) for b, B in ((0, BIT0), (1, BIT1))}
        res = []
        ok = True
        for a0 in (0, 1):
            for a1 in (0, 1):
                reg = (BIT1 if a0 else BIT0) | st[a1]
                if evolve(reg, 2) != reg: ok = False; break
                res.append(len(reg))
                # hit stage 0 once
                p = evolve(reg | IN, 400)
                if p is None:
                    # a carry escaped the grid? fall back to slower handling
                    p = evolve(reg | IN, 260)
                if p is None: ok = False; break
                rest2, gl2 = split_gliders(p)
                n0 = a0 ^ 1
                n1 = a1 ^ (a0 & 1)
                exp = (BIT1 if n0 else BIT0) | st[n1]
                if rest2 != exp or len(gl2) != (a0 & a1): ok = False; break
            if not ok: break
        if ok:
            print(name, "j=%d" % j, "shift", d, "pop(00)=%d" % res[0], "bbox", bbox(BIT0 | st[0]))
