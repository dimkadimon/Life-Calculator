"""Unary tier: a lone block pulled one diagonal cell per 2-glider salvo (sliding block memory).
Finds the salvos, then the closest spacing at which a train of them keeps working."""
from life import *
from lib import *
from fast import evolve
from blockmove_lib import BLOCK, g_on_lane

def salvo(k1, k2, back2, ph):
    g2 = g_on_lane(k2, back2)
    for _ in range(ph):
        g2 = step(g2)
    return g_on_lane(k1, 8) | g2

def train(s, count, gap):
    cells = set(BLOCK)
    for j in range(count):
        cells |= shift(s, -j * gap, -j * gap)
    return frozenset(cells)

def final_offset(cells, gens):
    r = evolve(cells, gens)
    if r is None or len(r) != 4 or norm(r) != BLOCK:
        return None
    return bbox(r)[:2]

if __name__ == "__main__":
    found = []
    for k1 in range(-7, 8):
        for k2 in range(-12, 13):
            for back2 in range(8, 30):
                for ph in range(4):
                    s = salvo(k1, k2, back2, ph)
                    if len(s) != 10 or len(components(s)) != 2:
                        continue
                    if final_offset(BLOCK | s, 400) == (-1, -1):
                        found.append((k1, k2, back2, ph))
    print("salvos pulling the block by (-1,-1):", found)
    for p in found:
        s = salvo(*p)
        for gap in range(8, 60):
            if all(final_offset(train(s, n, gap), 400 + 4 * gap * n) == (-n, -n) for n in (2, 3, 5, 9)):
                print(p, "closest working spacing:", gap, "diagonal cells =", 4 * gap, "generations")
                break
