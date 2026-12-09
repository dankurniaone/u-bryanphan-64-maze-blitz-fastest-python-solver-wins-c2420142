[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/dankurniaone/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/dankurniaone/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

[Bounty page](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz solver

A fast Python shortest-path solver for batches of grid mazes. It reads a batch from the input file and writes one answer per maze: the fewest 4-direction steps from `S` to `E`, or `-1` when `E` cannot be reached.

## How it stays fast

- Bidirectional BFS on a flat grid padded with walls, so neighbour checks never test bounds.
- One signed distance array: positive marks the search from `S`, negative marks the search from `E`.
- A greedy dive first on mostly open mazes. It only counts when the path it finds equals the Manhattan distance, which proves it shortest. Anything else falls back to BFS.
- A chain walk for one-cell-wide corridors, so a long corridor costs no per-layer setup.
- The search stops as soon as the two sides are deep enough that no shorter meeting can exist.

## Check it

```sh
python3 main.py < sample.txt
```

With the kit's examples, run the program with `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` set to the case folders, or use the kit's `grade-local`.

## Files

- `main.py` — the solver, standard library only
- `LICENSE` — MIT
