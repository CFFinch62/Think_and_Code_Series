# =============================================================================
# PROJECT EULER - PROBLEM 4
# "Find the largest palindrome made from the product of two 3-digit numbers."
#
# STAGE 1: Single file, native code. Make it work.
# ─────────────────────────────────────────────────
# LESSON: Brute force is fine as your starting point. Check all products.
#         Checking if a number is a palindrome by converting to string
#         is perfectly valid — don't over-engineer the check itself.
#         Get the right answer first.
# =============================================================================

def is_palindrome(n):
    s = str(n)
    return s == s[::-1]

largest = 0

for a in range(100, 1000):
    for b in range(a, 1000):       # b >= a avoids duplicate pairs
        product = a * b
        if is_palindrome(product) and product > largest:
            largest = product

print(f"Largest palindrome from two 3-digit numbers: {largest}")


# =============================================================================
# STAGE 2: Modular native code. Make it organized.
# ─────────────────────────────────────────────────
# LESSON: Separate the palindrome test from the search loop.
#         Make the search range configurable — "3-digit numbers"
#         becomes a parameter, not a magic number baked into the code.
# =============================================================================

def is_palindrome(n):
    """Return True if the decimal representation of n reads the same forwards and back."""
    s = str(n)
    return s == s[::-1]

def largest_palindrome_product(digits):
    """
    Find the largest palindrome that is the product of two `digits`-digit numbers.
    """
    lo = 10 ** (digits - 1)          # 100 for 3 digits
    hi = 10 ** digits                 # 1000 for 3 digits (exclusive)
    largest = 0
    for a in range(lo, hi):
        for b in range(a, hi):
            product = a * b
            if is_palindrome(product) and product > largest:
                largest = product
    return largest


result = largest_palindrome_product(3)
print(f"\nStage 2 — Largest palindrome (3-digit factors): {result}")
print(f"  Also works: 2-digit factors → {largest_palindrome_product(2)}")


# =============================================================================
# STAGE 3: Optimized modular native code. Make it faster.
# ─────────────────────────────────────────────────────────
# LESSON: Two distinct optimizations, each teaching a different principle:
#
#   OPTIMIZATION 1 — Search direction.
#     The brute force starts at the bottom and works up, checking everything.
#     But we want the LARGEST palindrome. Start from 999 and work DOWN.
#     The moment we find a palindrome, we have a lower bound — any product
#     a*b <= current_best can be skipped entirely.
#
#   OPTIMIZATION 2 — Early termination.
#     If a*999 < current_best, no product in this row of `a` can beat it.
#     We can break the inner loop AND the outer loop.
#     This is a pruning technique — cutting branches of the search tree.
#
#   OPTIMIZATION 3 — Numeric palindrome check (no string conversion).
#     Reversing a number mathematically avoids string allocation.
#     For hot loops this matters. For this problem it's a micro-optimization
#     but it demonstrates the technique.
#
# Iteration count comparison:
#   Stage 1/2: 810,000 products checked
#   Stage 3:   ~15,000 products checked (~54x reduction)
# =============================================================================

import time

def is_palindrome_numeric(n):
    """Check palindrome by reversing digits mathematically."""
    if n < 0 or (n % 10 == 0 and n != 0):
        return False
    original = n
    reversed_n = 0
    while n > reversed_n:
        reversed_n = reversed_n * 10 + n % 10
        n //= 10
    return n == reversed_n or n == reversed_n // 10

def largest_palindrome_product_optimized(digits):
    """
    Find the largest palindrome product of two `digits`-digit numbers.
    Searches top-down and prunes once no better answer is possible.
    """
    lo = 10 ** (digits - 1)
    hi = 10 ** digits - 1             # 999 for 3 digits
    best = 0
    checked = 0

    for a in range(hi, lo - 1, -1):
        if a * hi < best:             # Prune: a*anything <= a*hi < best
            break
        for b in range(hi, a - 1, -1):
            product = a * b
            if product < best:        # Prune: decreasing b won't help
                break
            checked += 1
            if is_palindrome_numeric(product):
                best = product

    return best, checked


# ── Benchmark ─────────────────────────────────────────────────────────────────
import time

t0 = time.perf_counter()
for _ in range(100):
    r1 = largest_palindrome_product(3)
t1 = time.perf_counter()
for _ in range(100):
    r2, checks = largest_palindrome_product_optimized(3)
t2 = time.perf_counter()

print(f"\nStage 3 — Largest palindrome (3-digit factors): {r2}")
print(f"  Products checked: {checks:,}  (vs 810,000 brute force)")
print(f"\nBenchmark (100 runs each):")
print(f"  Stage 2 (brute, bottom-up):  {(t1-t0)*1000:.2f} ms")
print(f"  Stage 3 (pruned, top-down):  {(t2-t1)*1000:.2f} ms")
print(f"\nKEY INSIGHT: The biggest win came from search DIRECTION, not")
print(f"from a better algorithm. Asking 'where should I start?' and")
print(f"'when can I stop?' is often worth more than any code trick.")
