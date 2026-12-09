# 0/1 Knapsack Blitz — Fastest Solver Wins

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/nyaa-desu/makefun-knapsack-blitz-20261209/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/nyaa-desu/makefun-knapsack-blitz-20261209/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

A single Python 3.13 program (`main.py`, standard library only, no network)
that solves batches of 0/1 knapsack instances exactly — every answer is the
proven optimal total value — while picking the cheapest exact method per
case, so it stays fast on the hidden tests.

## How it chooses a method

For each case, after dropping items that can never be used (weight over
capacity, or value zero or less):

1. **All fit** — if the usable items' total weight fits the capacity, the
   answer is just their total value.
2. **DP over capacity** — when `n * W` is small (≤ 2,000,000), a table of
   best value per capacity, updated with a list-comprehension shift-and-max
   step per item.
3. **DP over values** — when `n * sum(values)` is small instead, a table of
   minimum weight per total value, same update shape, mirrored.
4. **Meet-in-the-middle** — when neither table fits but `n ≤ 30`: split the
   items in half, enumerate each half's subsets, Pareto-prune both sides,
   and combine with a binary search.
5. **Pareto-frontier DP** — otherwise: keep only the non-dominated
   (weight, value) pairs and grow the frontier item by item.

When both DP tables fit, the smaller one runs. Python ints are unbounded,
so huge weights and values (up to 1e18 scale) need no special handling.

## Run

The program reads the batch from the input directory and writes one answer
line per case to the matching `.out` file in the output directory. Stdin is
closed and stdout is not read; all I/O goes through these directories.

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Input format: first integer `T` (number of cases); per case a line `N W`
followed by `N` lines `weight value`, all non-negative integers.

## License

MIT — see [LICENSE](LICENSE).
