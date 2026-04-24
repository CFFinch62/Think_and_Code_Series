# =============================================================================
# PROJECT EULER - PROBLEM 31
# "How many different ways can £2 be made using any number of coins?"
# Coins: 1p, 2p, 5p, 10p, 20p, 50p, £1 (100p), £2 (200p)
#
# STAGE 1: Single file, native code. Make it work.
# ─────────────────────────────────────────────────
# LESSON: Recursive enumeration. Try all combinations.
#         This is the direct translation of "how many ways?"
#         into "count every path through the coin choices."
#         It works. It's slow. It's a starting point.
# =============================================================================

COINS  = [1, 2, 5, 10, 20, 50, 100, 200]
TARGET = 200

def count_ways(target, coins, index=0):
    """Count ways to make target using coins[index:]."""
    if target == 0:
        return 1
    if target < 0 or index >= len(coins):
        return 0
    # Use current coin any number of times, OR skip it
    return (count_ways(target - coins[index], coins, index) +
            count_ways(target, coins, index + 1))

result = count_ways(TARGET, COINS)
print(f"Ways to make £2 with standard coins: {result}")


# =============================================================================
# STAGE 2: Modular native code. Make it organized.
# ─────────────────────────────────────────────────
# LESSON: The function is already reasonably general. Clean it up,
#         name it clearly, add memoization as a decorator (notice
#         how little code that takes), make the inputs configurable.
# =============================================================================

from functools import lru_cache

def coin_combinations(target, coins):
    """
    Count the number of ways to sum to target using the given coin denominations.
    Each denomination may be used any number of times.
    """
    coin_tuple = tuple(sorted(coins))  # Must be hashable for cache

    @lru_cache(maxsize=None)
    def ways(remaining, coin_index):
        if remaining == 0:
            return 1
        if remaining < 0 or coin_index >= len(coin_tuple):
            return 0
        return (ways(remaining - coin_tuple[coin_index], coin_index) +
                ways(remaining, coin_index + 1))

    return ways(target, 0)


result = coin_combinations(200, [1, 2, 5, 10, 20, 50, 100, 200])
print(f"\nStage 2 — Ways to make £2: {result}")
# Works for any denomination set:
print(f"  Ways to make 10 with [1,2,5]: {coin_combinations(10, [1, 2, 5])}")


# =============================================================================
# STAGE 3: Optimized modular native code. Make it faster.
# ─────────────────────────────────────────────────────────
# LESSON: Bottom-up DP (tabulation) vs top-down DP (memoization).
#
#   Both Stage 2 and Stage 3 are "dynamic programming."
#   Stage 2 is TOP-DOWN: start with the original problem, recurse down,
#     cache results on the way back up. Natural, readable, follows the
#     problem statement directly.
#   Stage 3 is BOTTOM-UP: start with the simplest subproblems, build up
#     to the answer. No recursion, no function call overhead, no stack.
#
#   THE COIN CHANGE DP TABLE:
#   dp[amount] = number of ways to make `amount`
#   Initialize: dp[0] = 1  (one way to make 0: use no coins)
#               dp[i] = 0  for i > 0
#
#   For each coin c:
#       For each amount a from c to target:
#           dp[a] += dp[a - c]
#   (Each coin extends existing combinations by "add one more of this coin")
#
#   This is the CANONICAL coin change problem, used in:
#   - Compiler register allocation
#   - Currency exchange systems
#   - Bin packing approximations
#   - Combinatorics research
# =============================================================================

import time

def coin_combinations_dp(target, coins):
    """
    Classic bottom-up DP for coin combinations.
    Time: O(target * len(coins))  Space: O(target)
    """
    dp = [0] * (target + 1)
    dp[0] = 1               # One way to make 0: use nothing

    for coin in sorted(coins):
        for amount in range(coin, target + 1):
            dp[amount] += dp[amount - coin]

    return dp[target]


# ── Benchmark ─────────────────────────────────────────────────────────────────
import time

COINS  = [1, 2, 5, 10, 20, 50, 100, 200]
TARGET = 200
REPS   = 5_000

t0 = time.perf_counter()
for _ in range(REPS):
    r1 = coin_combinations(TARGET, COINS)
t1 = time.perf_counter()
for _ in range(REPS):
    r2 = coin_combinations_dp(TARGET, COINS)
t2 = time.perf_counter()

print(f"\nStage 3 — Ways to make £2: {r2}")
print(f"\nBenchmark ({REPS:,} runs each):")
print(f"  Stage 2 (top-down / lru_cache):  {(t1-t0)*1000:.2f} ms")
print(f"  Stage 3 (bottom-up / table):     {(t2-t1)*1000:.2f} ms")
print(f"  Speedup: ~{(t1-t0)/(t2-t1):.1f}x")
print()
print("  BOTH ARE CORRECT. BOTH ARE DYNAMIC PROGRAMMING.")
print("  Top-down: think recursively, cache the overlapping subproblems.")
print("  Bottom-up: think iteratively, fill a table in dependency order.")
print("  Bottom-up avoids Python's recursion overhead and call stack limits.")
print("  Understanding both forms makes you fluent in DP, not just aware of it.")
