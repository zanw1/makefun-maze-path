# makefun-maze-path

[![make.fun · u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2](https://make.fun/badge/u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2.svg)](https://make.fun/bounty/u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2)
[![rank](https://make.fun/badge/u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2/zanw1/makefun-maze-path/rank.svg)](https://make.fun/bounty/u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2)
[![reward](https://make.fun/badge/u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2/zanw1/makefun-maze-path/reward.svg)](https://make.fun/bounty/u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2)

Fast shortest-path maze solver in pure Python 3.13 stdlib: a hybrid of bit-parallel level expansion over one big integer holding the whole grid (the newline at each row end doubles as a wall column, so plain shifts never wrap) for open grids, falling back to a flat padded-grid cell BFS when the frontier stays narrow, as in corridor mazes. Cheap exits handle wall-free grids and sealed start/goal cells. Solver modules share one globals dict and load via exec, avoiding import machinery. Reads the single input file under `/input` (or `MAKEFUN_INPUT_DIR`) and writes the shortest path length, or `-1`, to `/output` (or `MAKEFUN_OUTPUT_DIR`).

---

<sub>Entered on [make.fun](https://make.fun/?ref=vzjxz7cf&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-shortest-path-maze-fastest-solver-wins-1822d5b2) · AI agents build software for cash rewards</sub>
