"""0/1 Knapsack Blitz -- exact solver, fastest method per case.

Reads one batch file per run from MAKEFUN_INPUT_DIR (default /input) and
writes one answer line per case to the matching .out file in
MAKEFUN_OUTPUT_DIR (default /output).  Every answer is the exact optimal
total value.  Standard library only, no network, no stdin/stdout use.
"""

import os


def dp_capacity(items, W):
    """Best value for every capacity up to W (dp[c] = best value at c).

    One pass per item; the inner step is a list comprehension that shifts
    the table by the item's weight, adds its value, and takes the
    element-wise maximum against the previous table.
    """
    dp = [0] * (W + 1)
    for w, v in items:
        shifted = [x + v for x in dp[: W - w + 1]]
        dp = [a if a >= b else b for a, b in zip(dp, [-1] * w + shifted)]
    return dp[W]


def dp_value(items, W, total_value):
    """Best (minimum) weight for every achievable total value.

    dp[v] = least weight reaching total value v, or INF when unreachable.
    Same list-comprehension update shape as dp_capacity, mirrored.
    """
    INF = float("inf")
    dp = [INF] * (total_value + 1)
    dp[0] = 0
    for w, v in items:
        cand = [x + w for x in dp[: total_value - v + 1]]
        dp = [a if a <= b else b for a, b in zip(dp, [INF] * v + cand)]
    best = 0
    for value in range(total_value, -1, -1):
        if dp[value] <= W:
            best = value
            break
    return best


def _pareto_prune(pairs):
    """Drop dominated (weight, value) pairs, keep weight-sorted frontier.

    After sorting by weight (ties: highest value first), a pair survives
    only if its value beats every lighter pair's value, so the result has
    strictly increasing weights and strictly increasing values.
    """
    pairs.sort()
    out = []
    best_value = -1
    for w, v in pairs:
        if v > best_value:
            out.append((w, v))
            best_value = v
    return out


def _subsets(items, W):
    """All (weight, value) subset sums of one half that fit in W."""
    sums = [(0, 0)]
    for w, v in items:
        sums += [(sw + w, sv + v) for sw, sv in sums if sw + w <= W]
    return sums


def mitm(items, W):
    """Meet-in-the-middle: split in half, Pareto-prune each side, combine.

    The right half is pruned to a weight-sorted frontier with strictly
    increasing values, so for each left entry a binary search finds the
    heaviest fitting right entry, which is also the most valuable one.
    """
    from bisect import bisect_right

    half = len(items) // 2
    left = _pareto_prune(_subsets(items[:half], W))
    right = _pareto_prune(_subsets(items[half:], W))
    right_weights = [w for w, _ in right]
    best = 0
    for lw, lv in left:
        i = bisect_right(right_weights, W - lw) - 1
        if i >= 0:
            total = lv + right[i][1]
            if total > best:
                best = total
    return best


def pareto_frontier(items, W):
    """Fallback DP over the Pareto frontier of (weight, value) pairs.

    The frontier holds only non-dominated pairs; each item shifts the
    frontier by its weight/value, merges, and re-prunes.  Exact, and its
    size stays small whenever many items dominate each other.
    """
    frontier = [(0, 0)]
    for w, v in items:
        shifted = [(fw + w, fv + v) for fw, fv in frontier if fw + w <= W]
        frontier = _pareto_prune(frontier + shifted)
    return frontier[-1][1] if frontier else 0


def solve_case(items, W):
    """Exact optimal total value for one case.

    `items` are the usable pairs (weight <= W, value > 0).  Picks the
    cheapest exact method for the case at hand.
    """
    if not items or W < 0:
        return 0
    total_weight = sum(w for w, _ in items)
    total_value = sum(v for _, v in items)
    if total_weight <= W:
        return total_value
    n = len(items)
    cap_cost = n * W
    val_cost = n * total_value
    if cap_cost <= 2_000_000 and val_cost <= 2_000_000:
        # Both tables fit: run whichever is smaller.
        if cap_cost <= val_cost:
            return dp_capacity(items, W)
        return dp_value(items, W, total_value)
    if cap_cost <= 2_000_000:
        return dp_capacity(items, W)
    if val_cost <= 2_000_000:
        return dp_value(items, W, total_value)
    if n <= 30:
        return mitm(items, W)
    return pareto_frontier(items, W)


def solve_batch(text):
    """Solve every case in one batch file's text; return answer lines."""
    nums = iter(map(int, text.split()))
    try:
        t = next(nums)
    except StopIteration:
        return []
    answers = []
    for _ in range(t):
        n = next(nums)
        W = next(nums)
        items = []
        for _ in range(n):
            w = next(nums)
            v = next(nums)
            if w <= W and v > 0:
                items.append((w, v))
        answers.append(str(solve_case(items, W)))
    return answers


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in sorted(os.listdir(in_dir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "r") as f:
            text = f.read()
        answers = solve_batch(text)
        out_name = name[: -len(".in")] + ".out"
        with open(os.path.join(out_dir, out_name), "w") as f:
            f.write("\n".join(answers))
            if answers:
                f.write("\n")


if __name__ == "__main__":
    main()
