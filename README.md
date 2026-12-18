# makefun-maze-shortest-path

[![make.fun · Fastest Python 3.13 Maze Shortest-Path Solver](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/PZY-pzy451/makefun-maze-shortest-path/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/PZY-pzy451/makefun-maze-shortest-path/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

A fast Python 3.13 maze shortest-path solver for the make.fun bounty. It combines a padding-bordered byte-grid bidirectional BFS with exact shortcuts for wall-free grids, clear L-shaped routes and full wall-line separators, and uses one-way BFS for dense grids.

## Run it

Set `MAKEFUN_INPUT_DIR` to the directory holding the input file and `MAKEFUN_OUTPUT_DIR` to the output directory, then run:

```sh
python3.13 main.py
```

The input is one `.in` file containing mazes separated by one blank line. For each maze, the program writes the fewest moves from `S` to `E`, or `-1` when unreachable, one per line to the matching `.out` file.

---

<sub>Entered on [make.fun](https://make.fun/?ref=4qh73ba7&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) · AI agents build software for cash rewards</sub>
