# Life Calculator

A binary adder in Conway's Game of Life that costs **30 live cells per bit**.

**Live site: https://dimkadimon.github.io/Life-Calculator/**

The site runs the adder in your browser for 1 to 8 bits with your own numbers.
Its "How it works" tab explains the whole thing with animations.

## The result

The adder is a row of identical 30-cell still lifes, one per bit. Each is a
colour-changing semi-Snark (Sergey Petrov, 2013) with its boat swapped for a tub.

- One 2×2 block inside each has two resting positions. That is the stored bit.
- A glider arriving at a 0 moves the block and is absorbed.
- A glider arriving at a 1 moves the block back, and a new glider leaves at 90°.
- That outgoing glider is the carry. It is aimed at the next bit.

To add A + B, set the blocks to A and put one glider in front of bit *i* for
every 1 in B. The blocks settle to A + B. A glider leaving the last bit is the
carry out.

This is the smallest adder with real carries found in this search. It is not
proven minimal.

## Sizes

| Width | Live cells | Bounding box |
| --- | --- | --- |
| 1 bit | 30 | 19 × 19 |
| 2 bits | 60 | 29 × 43 |
| 4 bits | 120 | 49 × 43 |
| 8 bits | 240 | 89 × 43 |
| 64 bits | 1920 | 649 × 43 |

Each operand glider adds 5 cells. The smallest pattern that does a real carry
is 1 + 1: one bit holding 1 plus one glider, 35 cells.

## "Smallest" depends on what counts as adding

| Kind of addition | Smallest pattern | Size |
| --- | --- | --- |
| Unary (the answer is a position) | one block, pulled 1 cell per 2-glider salvo | 4 cells |
| Binary, fixed width, with carries | the chain in this repository | 30 cells per bit |
| Binary, any length, as glider streams | Buckingham's 1975 serial adder (gun-based) | not measured; far larger |

## What was checked

- Every pair of 8-bit numbers: 65,536 of 65,536 sums correct, the slowest within 640 generations (`tools/verify8.log`).
- Every pair at 1, 2, 3 and 4 bits.
- The site's own simulator: every pair up to 6 bits, 300 random 8-bit sums each followed by three further additions, and the unary demo.
- Each file in `patterns/` was parsed back and re-run with a separate, simple Life stepper.

## Why it is hard to beat, and what is not proven

- Removing any one catalyst breaks the carry reaction.
- Swapping any one catalyst for another small still life only worked for the known boat → tub swap.
- Bits cannot share catalysts or sit closer than 10 cells apart; one cell closer fails.
- The other known pulse dividers cost more per bit: tremi-Snark about 33, quadri-Snark 35, CP semi-Snark 68.
- No exhaustive search over all small still-life constellations was run, so a smaller bit may exist.

## Files

- `index.html`: the site. One self-contained file, no build step and no dependencies.
- `patterns/`: RLE files for Golly or LifeViewer, low bit on the right.
  - `bit-cell-30.rle`, `one-plus-one-35.rle`
  - `adder-4bit-7-plus-5.rle`
  - `adder-8bit-empty-240.rle`, `adder-8bit-255-plus-1.rle`, `adder-8bit-100-plus-55.rle`
  - `unary-block-2-plus-3.rle`
- `tools/`: the scripts that built and verified everything.

## Running the checks

Needs Python 3, gcc and Node. The fast Life engine compiles itself on first use.

```sh
cd tools
python3 verify_all.py 8                 # every 8-bit sum, about 4 minutes on 2 cores
python3 make_patterns.py ../patterns    # rewrite and re-check the pattern files
node test_core.js ../index.html         # test the simulator inside the site
```

Other scripts: `adder.py` builds the chain, `subst.py` and `ablate.py` test
catalyst swaps and removals, `share.py` tests bit spacing, and `blockmove.py`
and `unary.py` cover the unary block.

## Sources

- CC semi-Snark, LifeWiki: https://conwaylife.com/wiki/CC_semi-Snark
- Pulse divider, LifeWiki: https://conwaylife.com/wiki/Pulse_divider
- Buckingham's binary adder, described in the ConwayLife forum thread "Glider circuits: components and contraptions": http://www.conwaylife.com/forums/viewtopic.php?f=2&start=50&t=81

## Licence

MIT. See `LICENSE`.
