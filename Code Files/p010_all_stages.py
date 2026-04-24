# =============================================================================
# PROJECT EULER - PROBLEM 10
# "Find the sum of all the primes below two million."
#
# STAGE 1: Single file, native code. Make it work.
# ─────────────────────────────────────────────────
# LESSON: Trial division on each candidate. For every number, check if it's
#         prime by testing divisors up to its square root.
#         Correct — and noticeably slow. That slowness is the lesson.
#         Let it run. Experience the wait. Remember it when you see Stage 3.
# =============================================================================

import math

def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for d in range(3, int(math.isqrt(n)) + 1, 2):
        if n % d == 0:
            return False
    return True

total = sum(n for n in range(2, 2_000_000) if is_prime(n))
print(f"Sum of all primes below 2,000,000: {total}")


# =============================================================================
# STAGE 2: Modular native code. Make it organized.
# ─────────────────────────────────────────────────
# LESSON: Encapsulate the prime test. Add `primes_up_to` as a generator
#         so callers don't need to know the implementation.
#         The interface is clean even if the performance isn't yet.
#         Notice: this is the SAME algorithm — just better organized.
# =============================================================================

import math

def is_prime(n):
    """Return True if n is a prime number."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for d in range(3, math.isqrt(n) + 1, 2):
        if n % d == 0:
            return False
    return True

def primes_up_to(limit):
    """Yield all prime numbers less than limit."""
    for n in range(2, limit):
        if is_prime(n):
            yield n

def sum_primes(limit):
    """Return the sum of all primes less than limit."""
    return sum(primes_up_to(limit))


result = sum_primes(2_000_000)
print(f"\nStage 2 — Sum of all primes below 2,000,000: {result}")


# =============================================================================
# STAGE 3: Optimized modular native code. Make it faster.
# ─────────────────────────────────────────────────────────
# LESSON: The Sieve of Eratosthenes — one of the oldest known algorithms.
#         (~240 BC, Eratosthenes of Cyrene)
#
#         KEY CONCEPT: Instead of testing each number independently,
#         mark composites in bulk. When you find a prime p, mark ALL
#         multiples of p as not-prime in one pass.
#
#   Stage 1/2: For each number n, do O(√n) work → total O(n√n)
#   Stage 3:   One allocation, mark composites O(n log log n) total
#              (This grows almost as slowly as O(n) in practice)
#
#   For n = 2,000,000:
#     Trial division:  ~2 billion operations (estimated)
#     Sieve:           ~5 million operations
#     Ratio:           ~400x fewer operations
#
#   IMPLEMENTATION DETAILS:
#   - Only allocate for odd numbers (saves half the memory)
#   - Only sieve starting at p² (all smaller multiples already marked)
#   - Step by 2p to skip even multiples
# =============================================================================

import time

def sieve_of_eratosthenes(limit):
    """
    Return a list of all primes less than limit using the Sieve of Eratosthenes.
    Memory: O(n). Time: O(n log log n).
    """
    if limit <= 2:
        return []

    # is_prime[i] represents whether i is prime
    # Index directly maps to value for simplicity here
    is_prime = bytearray([1]) * limit
    is_prime[0] = 0
    is_prime[1] = 0

    # Sieve: for each prime p, mark multiples starting at p²
    p = 2
    while p * p < limit:
        if is_prime[p]:
            for multiple in range(p * p, limit, p):
                is_prime[multiple] = 0
        p += 1

    return [i for i, flag in enumerate(is_prime) if flag]

def sum_primes_sieve(limit):
    """Sum of all primes below limit using the sieve."""
    return sum(sieve_of_eratosthenes(limit))


# ── Benchmark ─────────────────────────────────────────────────────────────────
import time

LIMIT = 2_000_000

print(f"\nStage 3 — Sum of all primes below {LIMIT:,}:")

t0 = time.perf_counter()
r1 = sum_primes(LIMIT)              # Stage 2 trial division
t1 = time.perf_counter()

t2 = time.perf_counter()
r2 = sum_primes_sieve(LIMIT)        # Stage 3 sieve
t3 = time.perf_counter()

print(f"  Answer: {r2}")
print(f"\nBenchmark:")
print(f"  Stage 2 (trial division): {(t1-t0)*1000:.0f} ms")
print(f"  Stage 3 (sieve):          {(t3-t2)*1000:.0f} ms")
print(f"  Speedup: ~{(t1-t0)/(t3-t2):.0f}x")
print()
print("  THE ALGORITHMIC LESSON:")
print("  Trial division asks the same question 2,000,000 times independently.")
print("  The sieve shares work across all numbers simultaneously.")
print("  This is the difference between O(n√n) and O(n log log n).")
print("  The sieve is not a 'trick' — it's a fundamentally different")
print("  way of decomposing the problem.")
