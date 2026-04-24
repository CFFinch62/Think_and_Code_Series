# =============================================================================
# PROJECT EULER - PROBLEM 1
# "Find the sum of all the multiples of 3 or 5 below 1000."
#
# STAGE 3: Optimized modular native code. Make it faster.
# ─────────────────────────────────────────────────────────
# Goal: O(1) closed-form solution using arithmetic series + inclusion-exclusion.
#
# LESSON: The loop in Stage 1 runs 1000 iterations. This runs in constant time
#         regardless of whether the limit is 1,000 or 1,000,000,000,000.
#         The optimization didn't come from profiling — it came from math.
#         Ask "what is this loop actually computing?" before you optimize it.
#
# MATH:
#   Sum of all multiples of k below n = k * T(floor((n-1)/k))
#   where T(m) = m*(m+1)/2  is the m-th triangular number.
#
#   Multiples of 3:  3+6+9+...  = 3 * T(333)
#   Multiples of 5:  5+10+15+.. = 5 * T(199)
#   Multiples of 15: 15+30+...  = 15 * T(66)   ← counted twice, subtract once
#
#   Total = sum(3) + sum(5) - sum(15)            ← inclusion-exclusion
# =============================================================================
import math
import time


def triangular(n):
    """Return the nth triangular number: 1+2+3+...+n = n*(n+1)/2."""
    return n * (n + 1) // 2

def sum_of_multiples_fast(factors, limit):
    """
    O(1) sum of all integers below limit divisible by any factor in factors.
    Uses inclusion-exclusion principle to avoid double-counting.
    Handles any number of factors via the inclusion-exclusion formula.
    """
    from math import gcd
    from functools import reduce
    from itertools import combinations

    def lcm(a, b):
        return a * b // gcd(a, b)

    def sum_multiples_of(k, limit):
        """Sum of multiples of k strictly below limit."""
        m = (limit - 1) // k
        return k * triangular(m)

    # Inclusion-exclusion over all non-empty subsets of factors
    total = 0
    for r in range(1, len(factors) + 1):
        for combo in combinations(factors, r):
            combined = reduce(lcm, combo)
            sign = (-1) ** (r + 1)
            total += sign * sum_multiples_of(combined, limit)
    return total


# ── Benchmark comparison ──────────────────────────────────────────────────────
import time

def sum_of_multiples_loop(factors, limit):
    return sum(n for n in range(limit) if any(n % f == 0 for f in factors))

BIG = 10_000_000

t0 = time.perf_counter()
r_loop = sum_of_multiples_loop([3, 5], BIG)
t1 = time.perf_counter()
r_fast = sum_of_multiples_fast([3, 5], BIG)
t2 = time.perf_counter()

print(f"Problem answer (limit=1000):  {sum_of_multiples_fast([3, 5], 1000)}")
print()
print(f"Benchmark at limit={BIG:,}:")
print(f"  Loop approach:  {r_loop}  ({(t1-t0)*1000:.2f} ms)")
print(f"  Formula approach: {r_fast}  ({(t2-t1)*1000:.4f} ms)")
print(f"  Speedup: ~{(t1-t0)/(t2-t1):.0f}x")
