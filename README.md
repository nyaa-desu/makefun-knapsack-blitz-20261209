# 0/1 Knapsack Blitz — Fastest Solver Wins

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/nyaa-desu/makefun-knapsack-blitz-20261209/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/nyaa-desu/makefun-knapsack-blitz-20261209/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An exact 0/1 knapsack solver in pure Python 3.13 (standard library only),
built for speed. It reads a batch of cases from `$MAKEFUN_INPUT_DIR/<id>.in`
and writes one optimal total value per case to
`$MAKEFUN_OUTPUT_DIR/<id>.out`.

Per case it picks the cheapest exact method the case's bounds allow:

- every usable item fits — answer is the sum of values;
- `n × W` small — DP over capacity, inner loop as a list comprehension;
- `n × sum(values)` small — DP over values (minimum weight per value);
- `n ≤ 30` — meet in the middle with Pareto-pruned halves and binary search;
- otherwise — a Pareto-frontier DP fallback.

## Run

```sh
MAKEFUN_INPUT_DIR=/tmp/knap-in MAKEFUN_OUTPUT_DIR=/tmp/knap-out \
  python3 -P -s main.py
```
