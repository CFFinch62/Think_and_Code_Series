# =============================================================================
# PROJECT EULER - PROBLEMS 18 & 67
# Problem 18: "Find the maximum total from top to bottom of the triangle below."
# Problem 67: "Find the maximum total from top to bottom in triangle.txt,
#              a 67-row triangle." (100-row file)
#
# These two problems are INTENTIONALLY paired by Project Euler.
# Problem 18 (15 rows) can be brute-forced. Problem 67 (100 rows) cannot.
# They exist to teach one lesson: brute force scales exponentially;
# dynamic programming scales linearly.
#
# STAGE 1: Single file, brute force. (Problem 18 ONLY — P67 is intractable.)
# ─────────────────────────────────────────────────────────────────────────────
# LESSON: Enumerate all paths from top to bottom.
#         At each row, go left or right. With 15 rows, there are 2^14 = 16,384
#         paths. Feasible. With 100 rows, there are 2^99 ≈ 633 quadrillion.
#         That's the wall we'll hit. Feel the limit before you solve it.
# =============================================================================

TRIANGLE_18 = [
    [75],
    [95, 64],
    [17, 47, 82],
    [18, 35, 87, 10],
    [20,  4, 82, 47, 65],
    [19,  1, 23, 75,  3, 34],
    [88,  2, 77, 73,  7, 63, 67],
    [99, 65,  4, 28,  6, 16, 70, 92],
    [41, 41, 26, 56, 83, 40, 80, 70, 33],
    [41, 48, 72, 33, 47, 32, 37, 16, 94, 29],
    [53, 71, 44, 65, 25, 43, 91, 52, 97, 51, 14],
    [70, 11, 33, 28, 77, 73, 17, 78, 39, 68, 17, 57],
    [91, 71, 52, 38, 17, 14, 91, 43, 58, 50, 27, 29, 48],
    [63, 66,  4, 68, 89, 53, 67, 30, 73, 16, 69, 87, 40, 31],
    [ 4, 62, 98, 27, 23,  9, 70, 98, 73, 93, 38, 53, 60,  4, 23],
]

def max_path_brute(triangle):
    """
    Find maximum path sum by recursive enumeration of all paths.
    Time: O(2^n). Fine for n=15. Catastrophic for n=100.
    """
    def descend(row, col):
        if row == len(triangle) - 1:
            return triangle[row][col]
        return triangle[row][col] + max(
            descend(row + 1, col),
            descend(row + 1, col + 1)
        )
    return descend(0, 0)

result = max_path_brute(TRIANGLE_18)
print(f"Problem 18 — Max path sum (brute force): {result}")
print(f"  Paths explored: 2^14 = {2**14:,}")


# =============================================================================
# STAGE 2: Modular native code. (Both P18 and P67 via same function)
# ─────────────────────────────────────────────────────────────────────────────
# LESSON: Abstract the triangle as data, separate loading from solving.
#         The brute force function is clean and general — but still slow.
#         This stage sets up the architecture for the Stage 3 payoff.
# =============================================================================

def parse_triangle(text):
    """Parse a whitespace-delimited triangle into a list of lists."""
    return [[int(x) for x in row.split()] for row in text.strip().splitlines()]

def max_path_brute(triangle):
    """Recursive enumeration. Correct for small triangles. O(2^n)."""
    def descend(row, col):
        if row == len(triangle) - 1:
            return triangle[row][col]
        return triangle[row][col] + max(
            descend(row + 1, col),
            descend(row + 1, col + 1)
        )
    return descend(0, 0)

def load_triangle_file(filename):
    """Load a triangle from a text file (one row per line)."""
    with open(filename) as f:
        return parse_triangle(f.read())


TRIANGLE_TEXT_18 = """
75
95 64
17 47 82
18 35 87 10
20 4 82 47 65
19 1 23 75 3 34
88 2 77 73 7 63 67
99 65 4 28 6 16 70 92
41 41 26 56 83 40 80 70 33
41 48 72 33 47 32 37 16 94 29
53 71 44 65 25 43 91 52 97 51 14
70 11 33 28 77 73 17 78 39 68 17 57
91 71 52 38 17 14 91 43 58 50 27 29 48
63 66 4 68 89 53 67 30 73 16 69 87 40 31
4 62 98 27 23 9 70 98 73 93 38 53 60 4 23
"""

t18 = parse_triangle(TRIANGLE_TEXT_18)
print(f"\nStage 2 — Problem 18 (brute): {max_path_brute(t18)}")


# =============================================================================
# STAGE 3: Dynamic Programming solution. Solves BOTH P18 and P67.
# ─────────────────────────────────────────────────────────────────────────────
# LESSON: This is the canonical introduction to dynamic programming.
#
#   THE KEY INSIGHT:
#   The brute force has overlapping subproblems. When computing the best
#   path through row 5, position 3, you compute it thousands of times —
#   once for every path that passes through it from above.
#
#   THE DP INSIGHT:
#   Work bottom-up. For each cell, compute the best path FROM that cell
#   to the bottom. You only need the row below you to do this.
#
#   Bottom row: best[i] = triangle[-1][i]   (already at the bottom)
#   Each row above: best[i] = triangle[row][i] + max(best[i], best[i+1])
#
#   After one upward pass, best[0] = maximum path from apex to base.
#
#   TIME:  O(n²)  — visit each cell exactly once
#   SPACE: O(n)   — only keep one row at a time
#
#   For 100-row triangle: 5,050 operations vs 633 quadrillion.
#   SAME CORRECT ANSWER. This is not an approximation.
# =============================================================================

import time
import copy

def max_path_dp(triangle):
    """
    Maximum path sum using bottom-up dynamic programming.
    Time: O(n²). Space: O(n). Works for any size triangle.
    """
    # Work on a copy — we modify in place for space efficiency
    dp = list(triangle[-1])          # Start with the bottom row

    for row in reversed(range(len(triangle) - 1)):
        for col in range(len(triangle[row])):
            dp[col] = triangle[row][col] + max(dp[col], dp[col + 1])

    return dp[0]


# ── Test on Problem 18 ────────────────────────────────────────────────────────
t18 = parse_triangle(TRIANGLE_TEXT_18)
print(f"\nStage 3 — Problem 18 (DP): {max_path_dp(t18)}")

# ── Benchmark on Problem 18 ───────────────────────────────────────────────────
import time

REPS = 500

t0 = time.perf_counter()
for _ in range(REPS):
    r1 = max_path_brute(t18)
t1 = time.perf_counter()
for _ in range(REPS):
    r2 = max_path_dp(t18)
t2 = time.perf_counter()

print(f"\nBenchmark on 15-row triangle ({REPS:,} runs):")
print(f"  Brute force: {(t1-t0)*1000:.2f} ms")
print(f"  DP:          {(t2-t1)*1000:.2f} ms")
print(f"  Speedup: ~{(t1-t0)/(t2-t1):.0f}x  (and this is the SMALL triangle)")

# ── Problem 67 inline (100-row triangle) ──────────────────────────────────────
# The 100-row triangle data for P67.
# In a real setup this would be loaded from triangle.txt (Project Euler provides it).
# We include a small demonstration here and note where to load the file.

print()
print("─" * 60)
print("PROBLEM 67: 100-row triangle")
print("─" * 60)
print("Load via: triangle = load_triangle_file('triangle.txt')")
print("Solve via: max_path_dp(triangle)")
print()
print("  Brute force would require 2^99 ≈ 633,000,000,000,000,000,000,000,000,000")
print("  path evaluations. At 1 billion/second: ~20 quadrillion years.")
print()
print("  DP solves it in 5,050 cell evaluations. Microseconds.")
print()
print("  SAME FUNCTION. SAME CODE. The algorithm that solved P18")
print("  in one millisecond also solves P67. No modification required.")
print("  This is what 'general solution' means.")
