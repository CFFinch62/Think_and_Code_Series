# =============================================================================
# PROJECT EULER - PROBLEM 2
# "By considering the terms in the Fibonacci sequence whose values do not
#  exceed four million, find the sum of the even-valued terms."
#
# STAGE 1: Single file, native code. Make it work.
# ─────────────────────────────────────────────────
# LESSON: Build the sequence explicitly. Check each value. Sum the ones
#         that match. This is the most direct reading of the problem.
#         Don't skip steps even if you "see" a shortcut.
# =============================================================================

a, b = 1, 2
total = 0

while a <= 4_000_000:
    if a % 2 == 0:
        total += a
    a, b = b, a + b

print(f"Sum of even Fibonacci terms up to 4,000,000: {total}")


# =============================================================================
# STAGE 2: Modular native code. Make it organized.
# ─────────────────────────────────────────────────
# LESSON: Separate the sequence generation from the filtering logic.
#         fibonacci_up_to() is a general tool. The filter is the problem.
#         Notice how the generator pattern makes this read like English:
#         "sum x for x in fibonacci up to limit if x is even"
# =============================================================================

def fibonacci_up_to(limit):
    """Yield Fibonacci numbers up to and including limit."""
    a, b = 1, 2
    while a <= limit:
        yield a
        a, b = b, a + b

def sum_filtered_fibonacci(limit, predicate):
    """Sum Fibonacci numbers up to limit that satisfy predicate."""
    return sum(n for n in fibonacci_up_to(limit) if predicate(n))


result = sum_filtered_fibonacci(4_000_000, lambda n: n % 2 == 0)
print(f"\nStage 2 — Sum of even Fibonacci terms up to 4,000,000: {result}")


# =============================================================================
# STAGE 3: Optimized modular native code. Make it faster.
# ─────────────────────────────────────────────────────────
# LESSON: Discover the hidden pattern — every THIRD Fibonacci number is even.
#
#   F sequence: 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144 ...
#   Even terms:       2,       8,       34,        144 ...
#               ──── every 3rd term ────
#
# So instead of generating all terms and filtering, generate only even terms.
# Each even Fibonacci satisfies: E(n+1) = 4*E(n) + E(n-1)
# This skips 2 out of every 3 iterations.
#
# For 4 million this isn't dramatic — Fibonacci grows exponentially so there
# are only ~20 terms regardless. But for enormous limits, this matters.
# More importantly: this is an example of pattern recognition as optimization.
# =============================================================================

import time

def sum_even_fibonacci_direct(limit):
    """
    Generate only even Fibonacci terms using the recurrence E(n+1) = 4*E(n) + E(n-1).
    Processes 1/3 as many iterations as the naive approach.
    """
    a, b = 2, 8   # First two even Fibonacci numbers
    total = 0
    while a <= limit:
        total += a
        a, b = b, 4 * b + a
    return total


# ── Side-by-side timing ───────────────────────────────────────────────────────
import time

LIMIT = 4_000_000_000_000  # 4 trillion — stress test

t0 = time.perf_counter()
r1 = sum_filtered_fibonacci(LIMIT, lambda n: n % 2 == 0)
t1 = time.perf_counter()
r2 = sum_even_fibonacci_direct(LIMIT)
t2 = time.perf_counter()

print(f"\nStage 3 — Problem answer (limit=4,000,000): {sum_even_fibonacci_direct(4_000_000)}")
print(f"\nBenchmark at limit={LIMIT:,}:")
print(f"  Stage 2 (generate all, filter): {r1}  ({(t1-t0)*1000:.4f} ms)")
print(f"  Stage 3 (even terms only):      {r2}  ({(t2-t1)*1000:.4f} ms)")
print()
print("  PATTERN DISCOVERED: Every 3rd Fibonacci number is even.")
print("  The optimization is mathematical insight, not code tricks.")
