# =============================================================================
# PROJECT EULER - PROBLEM 14
# "Which starting number, under one million, produces the longest
#  Collatz sequence?"
#
# THE COLLATZ SEQUENCE: Starting from n,
#   If n is even:  next = n / 2
#   If n is odd:   next = 3n + 1
#   Repeat until n = 1.
# It is conjectured (but unproven) that this always terminates.
#
# STAGE 1: Single file, native code. Make it work.
# ─────────────────────────────────────────────────
# LESSON: Implement the rules directly. Count steps. Find the max.
#         This is a faithful translation — nothing more.
# =============================================================================

def collatz_length(n):
    count = 1
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        count += 1
    return count

best_start = 1
best_length = 1

for start in range(1, 1_000_000):
    length = collatz_length(start)
    if length > best_length:
        best_length = length
        best_start = start

print(f"Starting number under 1,000,000 with longest Collatz sequence: {best_start}")
print(f"Sequence length: {best_length}")


# =============================================================================
# STAGE 2: Modular native code. Make it organized.
# ─────────────────────────────────────────────────
# LESSON: Separate concerns. The Collatz rule, the length function,
#         and the search are three different ideas.
# =============================================================================

def collatz_next(n):
    """Return the next value in the Collatz sequence after n."""
    return n // 2 if n % 2 == 0 else 3 * n + 1

def collatz_length(n):
    """Return the number of steps to reach 1 from n (inclusive of both endpoints)."""
    count = 1
    while n != 1:
        n = collatz_next(n)
        count += 1
    return count

def longest_collatz_start(limit):
    """Return (start, length) for the number below limit with the longest Collatz chain."""
    return max(range(1, limit), key=collatz_length)


start = longest_collatz_start(1_000_000)
print(f"\nStage 2 — Longest Collatz start under 1,000,000: {start}")
print(f"  Chain length: {collatz_length(start)}")


# =============================================================================
# STAGE 3: Optimized modular native code. Make it faster.
# ─────────────────────────────────────────────────────────
# LESSON: MEMOIZATION — the most important optimization technique you'll
#         encounter in this problem set.
#
#   The Core Observation:
#   When computing collatz_length(13):
#     13 → 40 → 20 → 10 → 5 → 16 → 8 → 4 → 2 → 1   (10 steps)
#   When computing collatz_length(26):
#     26 → 13 → [we've been here] → ... → 1
#     Once we reach 13, we already know it takes 10 more steps.
#
#   Without memoization: recompute the 13→1 chain from scratch.
#   With memoization: look it up in O(1).
#
#   The sequence chains OVERLAP MASSIVELY. Starting from 1,000,000 numbers,
#   the paths merge into a relatively small set of subchains.
#   Memoization turns O(n * avg_chain_length) into approximately O(n).
#
#   IMPLEMENTATION: A simple dictionary. Once computed, never recompute.
#   Python's @lru_cache does this automatically — but understanding WHY
#   you're caching matters more than knowing the decorator exists.
# =============================================================================

import time

# ── Manual memoization (shows the concept explicitly) ─────────────────────────
_cache = {1: 1}

def collatz_length_memo(n):
    """
    Collatz chain length with manual memoization.
    Build up the chain until we hit a known value, then
    fill in all intermediate results on the way back.
    """
    # Build the path until we hit something cached
    path = []
    current = n
    while current not in _cache:
        path.append(current)
        current = current // 2 if current % 2 == 0 else 3 * current + 1

    # Fill in path entries from the known endpoint
    length = _cache[current]
    for value in reversed(path):
        length += 1
        _cache[value] = length

    return _cache[n]

def longest_collatz_start_memo(limit):
    best_start = 1
    best_len = 1
    for n in range(1, limit):
        length = collatz_length_memo(n)
        if length > best_len:
            best_len = length
            best_start = n
    return best_start, best_len


# ── Benchmark ─────────────────────────────────────────────────────────────────
import time

LIMIT = 1_000_000

t0 = time.perf_counter()
start_naive  = longest_collatz_start(LIMIT)
len_naive    = collatz_length(start_naive)
t1 = time.perf_counter()

_cache = {1: 1}   # Reset cache for clean benchmark
start_memo, len_memo = longest_collatz_start_memo(LIMIT)
t2 = time.perf_counter()

print(f"\nStage 3 — Longest Collatz start under 1,000,000: {start_memo}")
print(f"  Chain length: {len_memo}")
print(f"\nBenchmark:")
print(f"  Stage 1/2 (no memoization):  {(t1-t0)*1000:.0f} ms")
print(f"  Stage 3 (memoized):          {(t2-t1)*1000:.0f} ms")
print(f"  Speedup: ~{(t1-t0)/(t2-t1):.1f}x")
print()
print("  WHAT MEMOIZATION ACTUALLY IS:")
print("  It is the recognition that overlapping subproblems exist,")
print("  and the decision to pay O(1) space per result to avoid")
print("  recomputing it. The cache turns repeated work into a lookup.")
print("  This exact pattern — store results of subproblems — is the")
print("  foundation of dynamic programming.")
