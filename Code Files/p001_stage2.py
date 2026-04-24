# =============================================================================
# PROJECT EULER - PROBLEM 1
# "Find the sum of all the multiples of 3 or 5 below 1000."
#
# STAGE 2: Modular native code. Make it organized.
# ─────────────────────────────────────────────────
# Goal: extract the reusable idea. The function `sum_of_multiples` is not
# just for this problem — it captures a pattern you will see again.
#
# LESSON: When you find yourself writing "for n in range(limit): if n % k..."
#         more than once, that's a function waiting to be born.
#         Name it after WHAT it does, not HOW it does it.
# =============================================================================

def is_multiple_of_any(n, factors):
    """Return True if n is a multiple of any value in factors."""
    return any(n % f == 0 for f in factors)

def sum_of_multiples(factors, limit):
    """Sum all integers below limit that are multiples of any factor."""
    return sum(n for n in range(limit) if is_multiple_of_any(n, factors))


# ── Solution ──────────────────────────────────────────────────────────────────
result = sum_of_multiples([3, 5], 1000)
print(f"Sum of multiples of 3 or 5 below 1000: {result}")

# ── Reusability demonstration ─────────────────────────────────────────────────
# Same function, different inputs — no rewriting needed.
print(f"Sum of multiples of 2 or 7 below 500:  {sum_of_multiples([2, 7], 500)}")
