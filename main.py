#!/usr/bin/env python3
"""0/1 Knapsack Blitz solver.

Reads the single batch file in /input/<id>.in, writes exact optimal
max total values, one per case, to /output/<id>.out.

Input format: first line T, then per case a line "N W", then N lines
"weight value". Bounds per case guarantee at least one of:
  n*W <= 2_000_000, n*sumV <= 2_000_000, n <= 30, or all items fit.
Strategy per case: trivial cases first, then meet-in-the-middle (n <= 30),
else DP over capacity or over value, whichever is smaller.
Pure stdlib, no I/O besides the batch file.
"""

import bisect
import os
import sys


def dp_weight(items, W):
    """0/1 DP over capacity. Cost O(n*W)."""
    dp = [0] * (W + 1)
    for w, v in items:
        # Descending so each item is used at most once.
        for c in range(W, w - 1, -1):
            nv = dp[c - w] + v
            if nv > dp[c]:
                dp[c] = nv
    return dp[W]


def dp_value(items, sumV, W):
    """0/1 DP over value: dp[x] = min weight achieving value x."""
    INF = 1 << 62
    dp = [INF] * (sumV + 1)
    dp[0] = 0
    for w, v in items:
        for val in range(sumV, v - 1, -1):
            nw = dp[val - v] + w
            if nw < dp[val]:
                dp[val] = nw
    for val in range(sumV, -1, -1):
        if dp[val] <= W:
            return val
    return 0


def mitm(items, W):
    """Meet-in-the-middle for n <= 30."""
    n = len(items)
    half = n // 2
    left = items[:half]
    right = items[half:]

    # Enumerate right half, keep Pareto-optimal (weight, best value).
    subs = [(0, 0)]
    for w, v in right:
        subs += [(sw + w, sv + v) for sw, sv in subs if sw + w <= W]
    subs.sort()
    rws = []
    rvs = []
    best = -1
    for sw, sv in subs:
        if sv > best:
            rws.append(sw)
            rvs.append(sv)
            best = sv

    ans = 0
    subs_l = [(0, 0)]
    for w, v in left:
        subs_l += [(sw + w, sv + v) for sw, sv in subs_l if sw + w <= W]
    for sw, sv in subs_l:
        i = bisect.bisect_right(rws, W - sw) - 1
        if i >= 0:
            tot = sv + rvs[i]
            if tot > ans:
                ans = tot
    return ans


def solve_case(items, W):
    """items: list of (weight, value) with 0 < weight <= W, value > 0."""
    if not items:
        return 0
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v

    # NOTE: no dominance prune. The tempting rule "drop item B when another
    # item is no heavier and at least as valuable" is WRONG for 0/1
    # knapsack: both items can be taken together (ex1-brief: (4,40) and
    # (6,30) combine to 70, dropping the second loses 30). Any prune must
    # preserve combinations, so we rely on MITM / DP bounds instead.
    n = len(items)
    if n <= 30:
        return mitm(items, W)
    sumV = 0
    for _, v in items:
        sumV += v
    if W <= sumV:
        return dp_weight(items, W)
    return dp_value(items, sumV, W)


def main():
    in_dir = os.environ.get("KNAPSACK_INPUT_DIR", "/input")
    out_dir = os.environ.get("KNAPSACK_OUTPUT_DIR", "/output")
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    if not names:
        return 1
    name = names[0]
    case_id = name[:-3]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = list(map(int, f.read().split()))
    if not data:
        return 1
    t = data[0]
    idx = 1
    out_lines = []
    for _ in range(t):
        n = data[idx]
        W = data[idx + 1]
        idx += 2
        items = []
        for _ in range(n):
            w = data[idx]
            v = data[idx + 1]
            idx += 2
            if w <= W and v > 0:
                items.append((w, v))
        out_lines.append(str(solve_case(items, W)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w") as f:
        f.write("\n".join(out_lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
