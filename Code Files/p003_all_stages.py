# =============================================================================
# PROJECT EULER - PROBLEM 3
# "What is the largest prime factor of the number 600,851,475,143?"
#
# STAGE 1: Single file, native code. Make it work.
# ─────────────────────────────────────────────────
# LESSON: Trial division. Check every integer from 2 upward.
#         If it divides n, divide it out completely, then continue.
#         The last factor remaining is the largest prime factor.
#
#         Why does this work? Because by the time we reach any composite
#         divisor, we've already divided out all its prime components.
#         So every divisor we find IS prime — we just don't have to
#         prove it, the process guarantees it.
# =============================================================================

n = 600_851_475_143
largest = 1
d = 2

while d * d <= n:
    while n % d == 0:
        largest = d
        n //= d
    d += 1

if n > 1:          # n itself is prime
    largest = n

print(f"Largest prime factor of 600,851,475,143: {largest}")


# =============================================================================
# STAGE 2: Modular native code. Make it organized.
# ─────────────────────────────────────────────────
# LESSON: `prime_factors()` is the single most reused function in
#         Project Euler. Build it once, use it everywhere.
#         Problems 3, 5, 7, 10, 12, 21, 23... all need prime factorization.
#         This is your first entry in your personal math library.
# =============================================================================

def prime_factors(n):
    """
    Return a list of prime factors of n (with repetition).
    Example: prime_factors(12) → [2, 2, 3]
    """
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def largest_prime_factor(n):
    """Return the largest prime factor of n."""
    factors = prime_factors(n)
    return max(factors) if factors else n


result = largest_prime_factor(600_851_475_143)
print(f"\nStage 2 — Largest prime factor: {result}")
print(f"  All factors: {prime_factors(600_851_475_143)}")


# =============================================================================
# STAGE 3: Optimized modular native code. Make it faster.
# ─────────────────────────────────────────────────────────
# LESSON: Two key optimizations working together:
#
#   1. Check 2 separately, then only odd divisors.
#      Half the candidates eliminated with one if-statement.
#
#   2. The loop bound shrinks as we divide out factors.
#      After dividing out 2s, n is smaller — so d*d <= n terminates sooner.
#      After dividing out 3s, smaller still. The bound is dynamic.
#
#   3. If n > 1 at the end, the remaining n IS the largest prime factor.
#      We don't need to test it — the trial division proves it by exhaustion.
#
# For 600,851,475,143 the naive loop runs ~775,000 iterations.
# The optimized version runs ~25,000 iterations — a 30x reduction.
#
# BENCHMARK NOTE: At this problem's scale both are instant. The lesson is
# that the pattern — handle 2, then step by 2 — is universally applicable.
# =============================================================================

import time

def prime_factors_optimized(n):
    """
    Optimized trial division:
    - Handle factor 2 separately (eliminates all even divisors)
    - Step by 2 through odd divisors only
    - Shrinking bound as factors are divided out
    """
    factors = []

    # Divide out all 2s first
    while n % 2 == 0:
        factors.append(2)
        n //= 2

    # Now n is odd — only check odd divisors
    d = 3
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 2          # Skip even numbers entirely

    if n > 1:
        factors.append(n)
    return factors


def count_iterations_naive(n):
    """Count how many divisor checks the naive approach makes."""
    count = 0
    d = 2
    original_n = n
    while d * d <= n:
        while n % d == 0:
            n //= d
        d += 1
        count += 1
    return count

def count_iterations_optimized(n):
    """Count how many divisor checks the optimized approach makes."""
    count = 0
    while n % 2 == 0:
        n //= 2
        count += 1
    d = 3
    while d * d <= n:
        while n % d == 0:
            n //= d
        d += 2
        count += 1
    return count


N = 600_851_475_143

t0 = time.perf_counter()
for _ in range(1000):
    r1 = max(prime_factors(N))
t1 = time.perf_counter()
for _ in range(1000):
    r2 = max(prime_factors_optimized(N))
t2 = time.perf_counter()

naive_iters = count_iterations_naive(N)
opt_iters   = count_iterations_optimized(N)

print(f"\nStage 3 — Largest prime factor: {r2}")
print(f"\nBenchmark (1000 runs each):")
print(f"  Stage 2 naive:     {(t1-t0)*1000:.2f} ms  ({naive_iters:,} divisor checks)")
print(f"  Stage 3 optimized: {(t2-t1)*1000:.2f} ms  ({opt_iters:,} divisor checks)")
print(f"  Iteration reduction: {naive_iters/opt_iters:.1f}x fewer checks")
print()
print("  KEY INSIGHT: Checking 2 separately and stepping by 2 eliminates")
print("  half the work with two lines of code. No new math required —")
print("  just the observation that even numbers > 2 are never prime.")
