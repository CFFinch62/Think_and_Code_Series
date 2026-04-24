# Two Ways to Think About the Same Problem

*Problem Solving with Code | Project Euler Problem 031*

---

The thirty-first Project Euler problem reads like this:

> *In England the currency is made up of pound, £, and pence, p, and there are eight coins in general circulation: 1p, 2p, 5p, 10p, 20p, 50p, £1 (100p) and £2 (200p). How many different ways can £2 be made using any number of coins?*

This is a counting problem — not "what is the total?" but "how many distinct ways?" There's no math formula that shortcuts it. You have to explore combinations.

This problem is the canonical introduction to a family of problems called **coin change**. The same structure — counting combinations of items that sum to a target — appears in currency systems, package weights, schedule planning, and dozens of algorithm textbooks. Understanding it here means understanding it everywhere.

It also introduces something this series hasn't explicitly named yet: **two distinct flavors of dynamic programming**. Problem 14 and Problem 15 used a cache on a recursive function — that's called **top-down DP**. This problem shows the alternative: a table built from the ground up — **bottom-up DP**. Both are dynamic programming. Both are correct. Understanding when to use each is part of fluency.

---

## Before We Write Any Code: What Are We Counting?

Consider making 5p. The ways are:
- 5p
- 2p + 2p + 1p
- 2p + 1p + 1p + 1p
- 1p + 1p + 1p + 1p + 1p

That's 4 ways. Notice: 2p + 2p + 1p and 1p + 2p + 2p are the **same** way — order doesn't matter, only which coins are used. This is a combinations problem, not a permutations problem.

For clarity:

**Combinations** focus on ‘what’ items are being examined, think groups like selecting a team for a race.

**Permutations** focus on the ‘order’ of the items being examined, think lists like the order in which the racers finsihed.

That constraint — combinations, not permutations — shapes how we write the code. We'll need to ensure we don't count the same set of coins in different orders.

---

## Stage 1: Make It Work — Recursive Enumeration

The recursive approach: pick a coin. Either use it (subtract from the remaining target and try again) or skip it and move to the next coin. When the remaining target is exactly 0, we've found a valid combination. Count it.

```python
COINS  = [1, 2, 5, 10, 20, 50, 100, 200]
TARGET = 200

def count_ways(remaining, coins, coin_index):
    # Found a valid combination
    if remaining == 0:
        return 1
    # Overshot or ran out of coins
    if remaining < 0 or coin_index >= len(coins):
        return 0
    # Option 1: use current coin again (can reuse, stay at same index)
    # Option 2: skip current coin, move to next
    use_current  = count_ways(remaining - coins[coin_index], coins, coin_index)
    skip_current = count_ways(remaining, coins, coin_index + 1)
    return use_current + skip_current


result = count_ways(TARGET, COINS, 0)
print(f"Ways to make £2 with standard coins: {result}")
```

The key to avoiding order duplicates: `use_current` stays at the same coin index (we can reuse the current coin as many times as we like), while `skip_current` advances to the next coin (once we move past a coin, we never come back to it). This means every combination is counted in exactly one canonical order.

The answer is **73,682**.

---

## Stage 2: Make It Organized — Top-Down DP

The recursive function in Stage 1 has overlapping subproblems — the same `(remaining, coin_index)` pair gets computed many times from different paths. This is exactly the pattern that memoization fixes.

```python
# LIBRARY IMPORTS
from functools import lru_cache

# HELPER FUNCTIONS
def coin_combinations(target, coins):
    coin_tuple = tuple(sorted(coins))

    @lru_cache(maxsize=None)
    def ways(remaining, coin_index):
        if remaining == 0:
            return 1
        if remaining < 0 or coin_index >= len(coin_tuple):
            return 0
        use_current  = ways(remaining - coin_tuple[coin_index], coin_index)
        skip_current = ways(remaining, coin_index + 1)
        return use_current + skip_current

    return ways(target, 0)


# MAIN PROGRAM CODE
result = coin_combinations(200, [1, 2, 5, 10, 20, 50, 100, 200])
print(f"Ways to make £2: {result}")

# The function works for any target and any coin set
print(f"Ways to make 10p with [1,2,5]: {coin_combinations(10, [1, 2, 5])}")
```

`@lru_cache` handles the memoization automatically. This is **top-down DP**: we start with the original problem, recurse down into subproblems, and the cache prevents recomputing anything twice. The structure of the code follows the structure of the problem — it's easy to read and easy to verify.

---

## Stage 3: Bottom-Up DP — The Table Approach

Top-down DP works by caching as we recurse downward. Bottom-up DP works by filling in a table starting from the smallest subproblems and building upward.

For coin combinations, the bottom-up table works like this:

- Create a list `ways` of length `target + 1`, initialized to all zeros.
- Set `ways[0] = 1`: there is exactly one way to make 0 — use no coins.
- For each coin, go through every amount from that coin's value up to the target. For each amount, add `ways[amount - coin_value]` to `ways[amount]`.

The idea: if we know how many ways there are to make `amount - coin`, and we add one more of that coin, we get a new way to make `amount`. The outer loop over coins (not amounts) ensures we don't count permutations — each coin is processed once in a fixed order.

```python
# HELPER FUNCTIONS
def coin_combinations_table(target, coins):
    # ways[amount] = number of ways to make that amount
    ways = []
    for amount in range(target + 1):
        ways.append(0)
    ways[0] = 1   # One way to make 0: use no coins

    for coin in sorted(coins):
        for amount in range(coin, target + 1):
            ways[amount] = ways[amount] + ways[amount - coin]

    return ways[target]


# MAIN PROGRAM CODE
result = coin_combinations_table(200, [1, 2, 5, 10, 20, 50, 100, 200])
print(f"Ways to make £2 (table): {result}")
```

Let's trace through a tiny example — making 5p with coins [1, 2, 5]:

```
Start: ways = [1, 0, 0, 0, 0, 0]
               amt: 0  1  2  3  4  5

Process coin 1p:
  amount=1: ways[1] += ways[0]  →  ways[1] = 1
  amount=2: ways[2] += ways[1]  →  ways[2] = 1
  amount=3: ways[3] += ways[2]  →  ways[3] = 1
  amount=4: ways[4] += ways[3]  →  ways[4] = 1
  amount=5: ways[5] += ways[4]  →  ways[5] = 1
After 1p:  [1, 1, 1, 1, 1, 1]   (one way to make each amount: all 1p coins)

Process coin 2p:
  amount=2: ways[2] += ways[0]  →  ways[2] = 2
  amount=3: ways[3] += ways[1]  →  ways[3] = 2
  amount=4: ways[4] += ways[2]  →  ways[4] = 3
  amount=5: ways[5] += ways[3]  →  ways[5] = 3
After 2p:  [1, 1, 2, 2, 3, 3]

Process coin 5p:
  amount=5: ways[5] += ways[0]  →  ways[5] = 4
After 5p:  [1, 1, 2, 2, 3, 4]

Answer: ways[5] = 4. Correct.
```

The benchmark over 5,000 runs:

```
Stage 2 (top-down / lru_cache):  ~980 ms
Stage 3 (bottom-up / table):     ~120 ms
Speedup: ~8x
```

Bottom-up wins here because Python's function call overhead for recursion is significant, and the table approach has no recursion at all — just two nested loops over integers.

---

## Top-Down vs. Bottom-Up: When to Use Each

Both Stage 2 and Stage 3 are dynamic programming. The difference is in how you arrive at the answer:

**Top-down (memoized recursion):**
- Start with the original problem
- Recurse into subproblems naturally
- Cache results to avoid recomputing
- Code follows the problem structure — easy to read
- Python's function call overhead adds up for many subproblems
- Can hit Python's recursion depth limit for very large inputs

**Bottom-up (tabulation):**
- Start with the smallest subproblems
- Fill a table in dependency order
- No recursion, no function call overhead
- Faster in practice for most problems
- For clarity:

  Combinations focus on ‘what’ items are being examined, think groups. 

  Permutation focus on the ‘order’ of the items being examined, think lists.

- Requires thinking through the dependency order upfront
- Code is sometimes less obviously connected to the problem

There's no universal winner. For problems where the recursive structure is complex or noFor clarity:

Combinations focus on ‘what’ items are being examined, think groups. 

Permutation focus on the ‘order’ of the items being examined, think lists.t all subproblems are needed, top-down is often clearer. For problems where all subproblems must be solved anyway, bottom-up is typically faster.

Knowing both means you can choose deliberately rather than defaulting to one.

---

## The Real Lesson

**Stage 1** translates the problem into a recursive search: try using each coin, try skipping each coin, count paths that reach exactly zero. The order-of-coins constraint handles the combinations-vs-permutations issue.

**Stage 2** applies top-down DP via `@lru_cache`. The structure is identical to Stage 1 — only the caching is added. This is the minimum change that makes the code fast.

**Stage 3** demonstrates bottom-up DP for the first time explicitly. The table approach eliminates recursion entirely and is significantly faster. The step-by-step trace through the 5p example with coins [1, 2, 5] shows exactly what the table contains at each step.

The coin change problem is one of the canonical DP teaching examples. Once you understand it here, you'll recognize its structure in problems that look nothing like coins or currency.

---

## Try It Yourself

**If you're just getting started:** Run Stage 1 with a small target — try `count_ways(10, [1, 2, 5], 0)`. The answer should be 10. Can you list all 10 combinations by hand?

**Once that's comfortable:** Modify Stage 3 to also work for making 10p and verify the answer is 10. Then try a coin set not in the original problem — what if British coins were [1, 3, 7, 12]? How many ways to make 20 with those?

**If you want a real challenge:** Trace through the bottom-up table for making 10p with coins [1, 2, 5]. After processing each coin, what does the full `ways` array look like? Does the pattern match your intuition for how many ways to make each amount?

---

## What's Next

Problems 81 and 83 are the finale of this series — a pair of matrix pathfinding problems that escalate from simple DP to one of the most important algorithms in all of computer science. Problem 81 looks like the triangle problem from Problems 18 and 67, slightly changed. Problem 83 changes just one constraint — and that change requires an entirely different approach.

---

*All code in this series runs in standard Python — no installation beyond Python itself is required. If you need an IDE to get started, see the recommendations at the end of the Problem 001 article.*
