# =============================================================================
# PROJECT EULER - PROBLEM 15
# "Starting in the top left corner of a 20×20 grid, and only being able
#  to move right and down, how many routes are there through the grid?"
#
# STAGE 1: Single file, native code. Make it work.
# ─────────────────────────────────────────────────
# LESSON: Recursive path counting. At each cell, count paths going right
#         plus paths going down. Base case: at the bottom-right, there's
#         exactly one path (you're done).
#         This runs fine for small grids. Try 20×20 and feel the wait.
# =============================================================================

def count_paths(x, y, n):
    """Count routes from (x,y) to (n,n) moving only right or down."""
    if x == n or y == n:
        return 1            # Only one direction left — go straight
    return count_paths(x + 1, y, n) + count_paths(x, y + 1, n)

# Use a small grid to demonstrate (20x20 without memoization is too slow)
result_small = count_paths(0, 0, 10)
print(f"Routes through a 10×10 grid (brute force): {result_small}")
print(f"(20×20 brute force would take years — see Stage 3 for why)")


# =============================================================================
# STAGE 2: Modular native code. Make it organized.
# ─────────────────────────────────────────────────
# LESSON: Add memoization to the recursive solution. Notice how the
#         structure doesn't change — only the caching is added.
#         The modular form makes this one decorator away.
# =============================================================================

from functools import lru_cache

def lattice_paths(grid_size):
    """Count lattice paths through an n×n grid moving only right/down."""
    @lru_cache(maxsize=None)
    def count(x, y):
        if x == grid_size or y == grid_size:
            return 1
        return count(x + 1, y) + count(x, y + 1)
    return count(0, 0)


print(f"\nStage 2 — Routes through 20×20 grid: {lattice_paths(20)}")
print(f"  Verification 2×2: {lattice_paths(2)}  (should be 6)")


# =============================================================================
# STAGE 3: Closed-form combinatorics. O(1) solution.
# ─────────────────────────────────────────────────────
# LESSON: Every path through an n×n grid consists of exactly 2n steps:
#         n steps right and n steps down, in some order.
#         The number of distinct orderings = C(2n, n) — "2n choose n."
#
#   WHY:  Choose which n of the 2n steps will be "right" moves.
#         The remaining n are automatically "down."
#         Each distinct selection is a distinct path.
#
#   C(2n, n) = (2n)! / (n! * n!)
#
#   For n=20: C(40, 20) = 137,846,528,640
#
#   SIGNIFICANCE: This connects a spatial/visual problem (paths on a grid)
#   to combinatorics (counting arrangements). This bridge — "counting paths
#   is counting arrangements" — appears constantly in probability,
#   statistics, algorithm analysis, and computer graphics.
#
#   PASCAL'S TRIANGLE CONNECTION:
#   The dp table in memoized Stage 2 IS Pascal's Triangle.
#   C(2n, n) is the center element of row 2n of Pascal's Triangle.
#   Every lattice path count is a binomial coefficient.
# =============================================================================

import math
import time

def lattice_paths_formula(n):
    """O(1) lattice path count using the combinatorial formula C(2n, n)."""
    return math.comb(2 * n, n)

def lattice_paths_dp(n):
    """
    Bottom-up DP for lattice paths.
    dp[i][j] = number of paths to reach cell (i, j)
    Equivalent to building Pascal's Triangle.
    """
    dp = [[1] * (n + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            dp[i][j] = dp[i-1][j] + dp[i][j-1]
    return dp[n][n]


N = 20
print(f"\nStage 3 — Routes through {N}×{N} grid:")
print(f"  Formula C(40,20):   {lattice_paths_formula(N)}")
print(f"  DP (Pascal):        {lattice_paths_dp(N)}")
print(f"  Memoized recursion: {lattice_paths(N)}")
print(f"  All three give the same answer.")

import time
REPS = 10_000

t0 = time.perf_counter()
for _ in range(REPS):
    r1 = lattice_paths(N)
t1 = time.perf_counter()
for _ in range(REPS):
    r2 = lattice_paths_formula(N)
t2 = time.perf_counter()

print(f"\nBenchmark ({REPS:,} runs each):")
print(f"  Stage 2 (memoized recursion): {(t1-t0)*1000:.2f} ms")
print(f"  Stage 3 (formula):            {(t2-t1)*1000:.2f} ms")
print()
print("  THE LAYERED LESSON:")
print("  Stage 1: Paths are countable by recursion (but exponential)")
print("  Stage 2: Memoization reveals the overlapping subproblems")
print("           (the dp table IS Pascal's Triangle)")
print("  Stage 3: Mathematical insight collapses all of it to one formula")
print()
print("  Each stage reveals a new layer of the same structure.")
print("  You had to see all three to understand what C(2n,n) actually means.")
