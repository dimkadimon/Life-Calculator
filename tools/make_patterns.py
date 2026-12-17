"""Write the pattern files, then re-check each one by parsing it back and running it with the
slow reference stepper (life.py) on an unbounded plane."""
import os, sys
from life import *
from lib import norm, split_gliders
from adder import Adder
from unary import BLOCK, salvo, train

OUT = sys.argv[1]
K = 14                      # stage pitch 10, the tightest spacing that works
MIRROR = (-1, 0, 0, 1)      # low bit on the right, carries travel left


def origin(cells):
    x0, y0, _, _ = bbox(cells)
    return shift(cells, -x0, -y0)


def write(name, cells, comments):
    cells = origin(cells)
    x0, y0, x1, y1 = bbox(cells)
    with open(os.path.join(OUT, name), "w") as f:
        f.write(to_rle(cells, comments))
    return f"{name}: {len(cells)} cells, {x1 - x0 + 1} x {y1 - y0 + 1}"


def check_adder(name, n, a, b, gens):
    ad = Adder(n, K)
    start = origin(transform(ad.pattern(a, b), *MIRROR))
    got = parse_rle(open(os.path.join(OUT, name)).read())
    assert origin(got) == start, name
    # undo the mirror and the shift to origin, then run and decode
    ref = ad.pattern(a, b)
    rx0, ry0, rx1, _ = bbox(ref)
    cells = frozenset((rx1 - x, y + ry0) for x, y in got)
    assert cells == ref, name
    cells = run(cells, gens)
    total = a + b
    reg = ad.register(total % (1 << n))
    extra = cells - reg
    rest, gl = split_gliders(extra)
    ok = reg <= cells and not rest and len(gl) == total >> n
    return f"  re-run {gens} gens: {a} + {b} -> register {ad.read(cells - extra)}, carries out {len(gl)}: {'OK' if ok else 'FAIL'}"


def adder_file(name, n, a, b, title, gens):
    ad = Adder(n, K)
    cells = transform(ad.pattern(a, b), *MIRROR)
    print(write(name, cells, [title,
        f"{n}-bit ripple-carry adder: {n} tub-variant CC semi-Snarks (S. Petrov, 2013), 30 cells each.",
        "Low bit on the right. Each block's position is one bit; each glider adds 1 to its bit.",
        "A glider leaving at the far left is the carry out."]))
    print(check_adder(name, n, a, b, gens))


os.makedirs(OUT, exist_ok=True)
adder_file("bit-cell-30.rle", 1, 0, 0, "One bit of the adder, holding 0.", 50)
adder_file("one-plus-one-35.rle", 1, 1, 1, "1 + 1: the bit returns to 0 and one carry glider leaves.", 400)
adder_file("adder-4bit-7-plus-5.rle", 4, 7, 5, "7 + 5 = 12 on a 4-bit adder.", 800)
adder_file("adder-8bit-empty-240.rle", 8, 0, 0, "Empty 8-bit adder (register = 0, no operand gliders).", 50)
adder_file("adder-8bit-255-plus-1.rle", 8, 255, 1, "255 + 1 = 256: the carry ripples through all 8 bits and leaves.", 1500)
adder_file("adder-8bit-100-plus-55.rle", 8, 100, 55, "100 + 55 = 155 on an 8-bit adder.", 1500)

# Unary: a block pulled one diagonal cell per two-glider salvo; 2 salvos then 3 more.
s = salvo(-4, 2, 13, 3)
GAP = 9
cells = set(BLOCK)
for j in (0, 1, 4, 5, 6):       # a visible pause between the "2" and the "3"
    cells |= shift(s, -j * GAP, -j * GAP)
cells = frozenset(cells)
x0, y0, _, _ = bbox(cells)
print(write("unary-block-2-plus-3.rle", cells, [
    "Unary 2 + 3 = 5 with a single block as the register (sliding block memory).",
    "Each pair of gliders pulls the block one cell diagonally toward the gliders.",
    "Two pairs arrive, then three more; the block ends 5 cells from where it started."]))
got = parse_rle(open(os.path.join(OUT, "unary-block-2-plus-3.rle")).read())
assert got == origin(cells)
end = run(got, 500)
bx, by, _, _ = bbox(end)
ok = norm(end) == BLOCK and (bx + x0, by + y0) == (-5, -5)
print(f"  re-run 500 gens: block moved by ({bx + x0}, {by + y0}), nothing else left: {'OK' if ok else 'FAIL'}")

# The viewer's own RLE export must be the same pattern.
if len(sys.argv) > 2:
    js = parse_rle(open(sys.argv[2]).read())
    same = origin(js) == origin(transform(Adder(8, K).pattern(157, 99), *MIRROR))
    print("viewer export of 8-bit 157 + 99 identical to the verified pattern:", same)
