# Fastest Python 3.13 Maze Shortest-Path Solver

![Python 3.13](https://img.shields.io/badge/Python-3.13-blue)
![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-orange)
![MIT](https://img.shields.io/badge/license-MIT-green)

Entry for the make.fun bounty
[Fastest Python 3.13 Maze Shortest-Path Solver](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447).

`main.py` reads the single `.in` file in `MAKEFUN_INPUT_DIR` (else
`/input`), which holds one or more mazes separated by a blank line,
and writes one answer per maze to the matching `.out` file in
`MAKEFUN_OUTPUT_DIR` (else `/output`): the number of moves in a
shortest 4-direction path from `S` to `E`, or `-1` when `E` cannot be
reached. Python 3.13, standard library only.

## How it works

- Each maze is padded with a wall row above and below, and the
  newline at the end of each row counts as a wall, so a flat index
  step of `+-1` or `+-stride` can never leave the grid or wrap
  around an edge. A byte-translate turns walls into `1` and open
  cells into `0` in C speed, and the marks live in a list of small
  ints, which indexes faster than a `bytearray`.
- The search is a bidirectional breadth-first search, one whole
  level at a time. Cells reached from `S` are marked `2`, cells
  reached from `E` are marked `3`. While the two reached balls are
  disjoint the answer is at least `radius_S + radius_E + 1`, so the
  first step from one ball into the other proves the answer is
  exactly that sum: no per-cell distances are stored and the level
  does not need to be finished.
- The smaller frontier is expanded, with a bias towards the `S`
  side: `E`'s frontier must be less than half of `S`'s before `E`
  is expanded. On a maze with no path the `S` side then runs out
  first, without the `E` side having explored its whole region too,
  while on open grids the two balls still meet near the middle.
- A maze with no walls at all is answered directly with the
  row-plus-column distance.

## License

MIT, see `LICENSE`.
