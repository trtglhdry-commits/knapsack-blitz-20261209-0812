# Knapsack Blitz — Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/trtglhdry-commits/knapsack-blitz-20261209-0812/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/trtglhdry-commits/knapsack-blitz-20261209-0812/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver in pure Python 3.13 stdlib, built for the
[0/1 Knapsack Blitz](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
bounty on make.fun.

## Strategy

Per test case the solver picks the cheapest exact method the case bounds
allow:

- **Trivial cases first** — items heavier than the capacity are dropped,
  zero-value items are dropped, and if everything fits the answer is the
  sum of values.
- **No dominance prune** — the tempting rule "drop an item when another
  is no heavier and at least as valuable" is wrong for 0/1 knapsack:
  both items can be taken together, so dropping one loses real value.
- **Meet-in-the-middle** for n ≤ 30 — split in half, enumerate subsets,
  prune the second half to its Pareto frontier, binary-search the best
  complement.
- **DP over capacity** when n·W is the smaller bound, **DP over value**
  (min weight per value) when n·sumV is smaller — both bounded by the
  2,000,000-cell guarantee, so no case can blow up.

Tight loops, plain lists, no dependencies — startup plus solve stays
well inside the per-test time caps.
