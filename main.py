#!/usr/bin/env python3
"""Fast exact 0/1 knapsack solver for the make.fun bounty.

Reads one batch file from $MAKEFUN_INPUT_DIR (default /input), named
<id>.in, and writes one answer line per case to
$MAKEFUN_OUTPUT_DIR/<id>.out (default /output).

Per case the cheapest exact method is chosen from the four bounds the
competition guarantees:
  * every usable item fits  -> answer is the sum of values
  * n * W small             -> DP over capacity
  * n * sum(values) small   -> DP over values (min weight per value)
  * n <= 30                 -> meet in the middle
Standard library only, no network, no stdout/stderr output needed.
"""

import os
from bisect import bisect_right

INF = 1 << 62


def dp_capacity(items, W):
    """Max value with capacity W. items: list of (weight, value).

    List comprehensions run the inner loop at C speed, several times
    faster than an explicit reversed range loop.
    """
    dp = [0] * (W + 1)
    for wi, vi in items:
        shifted = [x + vi for x in dp[:W + 1 - wi]]
        tail = dp[wi:]
        dp[wi:] = [a if a > b else b for a, b in zip(tail, shifted)]
    return dp[W]


def dp_value(items, W, sum_v):
    """Min weight per value; answer is the largest value with weight <= W."""
    dp = [INF] * (sum_v + 1)
    dp[0] = 0
    for wi, vi in items:
        shifted = [x + wi for x in dp[:sum_v + 1 - vi]]
        head = dp[vi:]
        dp[vi:] = [a if a < b else b for a, b in zip(head, shifted)]
    for v in range(sum_v, -1, -1):
        if dp[v] <= W:
            return v
    return 0


def _pareto(pairs, W):
    """Keep only (weight, value) pairs no other pair beats."""
    pairs.sort()
    out = []
    best_v = -1
    for w, v in pairs:
        if v > best_v:
            out.append((w, v))
            best_v = v
    return out


def mitm(items, W):
    """Meet in the middle for n <= 30."""
    n = len(items)
    half = n // 2
    left = [(0, 0)]
    for wi, vi in items[:half]:
        left += [(w + wi, v + vi) for w, v in left if w + wi <= W]
    right = [(0, 0)]
    for wi, vi in items[half:]:
        right += [(w + wi, v + vi) for w, v in right if w + wi <= W]
    left = _pareto(left, W)
    right = _pareto(right, W)
    rw = [w for w, _ in right]
    rv = [v for _, v in right]
    best = 0
    for w, v in left:
        idx = bisect_right(rw, W - w) - 1
        tot = v + (rv[idx] if idx >= 0 else 0)
        if tot > best:
            best = tot
    return best


def solve_case(items, W):
    """items: usable (weight <= W, value > 0) pairs. Exact optimum."""
    n = len(items)
    if n == 0 or W == 0:
        return 0
    sum_w = 0
    sum_v = 0
    for wi, vi in items:
        sum_w += wi
        sum_v += vi
    if sum_w <= W:
        return sum_v
    cost_cap = n * W
    cost_val = n * sum_v
    if cost_cap <= 2_000_000 and cost_cap <= cost_val:
        return dp_capacity(items, W)
    if cost_val <= 2_000_000:
        return dp_value(items, W, sum_v)
    if cost_cap <= 2_000_000:
        return dp_capacity(items, W)
    if n <= 30:
        return mitm(items, W)
    # Guaranteed unreachable per the competition bounds; fall back to a
    # Pareto-frontier DP, which needs no allocation by W or by value.
    return pareto_dp(items, W)


def pareto_dp(items, W):
    """Exact DP over the Pareto frontier of (weight, value) pairs."""
    frontier = [(0, 0)]
    for wi, vi in items:
        cand = [(w + wi, v + vi) for w, v in frontier if w + wi <= W]
        merged = sorted(frontier + cand)
        frontier = []
        best_v = -1
        for w, v in merged:
            if v > best_v:
                frontier.append((w, v))
                best_v = v
    return frontier[-1][1] if frontier else 0


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [nm for nm in os.listdir(in_dir) if nm.endswith(".in")]
    names.sort()
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    ints = list(map(int, data.split()))
    pos = 0
    t = ints[0]
    pos = 1
    answers = []
    for _ in range(t):
        n_in = ints[pos]
        W = ints[pos + 1]
        pos += 2
        usable = []
        for _ in range(n_in):
            wi = ints[pos]
            vi = ints[pos + 1]
            pos += 2
            if wi <= W and vi > 0:
                usable.append((wi, vi))
        answers.append(str(solve_case(usable, W)))
    out_name = name[:-3] + ".out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(answers))
        f.write("\n")


if __name__ == "__main__":
    main()
