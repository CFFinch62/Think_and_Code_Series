# =============================================================================
# PROJECT EULER - PROBLEM 8
# "Find the thirteen adjacent digits in the 1000-digit number that have
#  the greatest product. What is the value of this product?"
#
# STAGE 1: Single file, native code. Make it work.
# ─────────────────────────────────────────────────
# LESSON: Parse the data, extract windows of 13, compute products.
#         The data is a string of digits — treat it as such.
#         The naive approach is clear and correct.
# =============================================================================

DATA = (
    "73167176531330624919225119674426574742355349194934"
    "96983520312774506326239578318016984801869478851843"
    "85861560789112949495459501737958331952853208805511"
    "12540698747158523863050715693290962295227443043557"
    "66896648950445244523161731856403098711121722383113"
    "62229893423380308135336276614282806444486645238749"
    "30358907296290491560440772390713810515859307960866"
    "70172427121883998797908792274921901699720888093776"
    "65727333001053367881220235421809751254540594752243"
    "52584907711670556013604839586446706324415722155397"
    "53697817977846174064955149290862569321978468622482"
    "83972241375657056057490261407972968652414535100474"
    "82166370484403199890008895243450658541227588666881"
    "16427171479924442928230863465674813919123162824586"
    "17866458359124566529476545682848912883142607690042"
    "24219022671055626321111109370544217506941658960408"
    "07198403850962455444362981230987879927244284909188"
    "84580156166097919133875499200524063689912560717606"
    "05886116467109405077541002256983155200055935729725"
    "71636269561882670428252483600823257530420752963450"
)

WINDOW = 13
best = 0

for i in range(len(DATA) - WINDOW + 1):
    product = 1
    for ch in DATA[i:i + WINDOW]:
        product *= int(ch)
    if product > best:
        best = product

print(f"Greatest product of {WINDOW} adjacent digits: {best}")


# =============================================================================
# STAGE 2: Modular native code. Make it organized.
# ─────────────────────────────────────────────────
# LESSON: Separate the data from the algorithm.
#         `max_sliding_window_product` doesn't know or care about Project Euler.
#         It works on any string of digits with any window size.
#         The digit-string-as-data pattern recurs in problems 16, 20, 25...
# =============================================================================

DATA = (
    "73167176531330624919225119674426574742355349194934"
    "96983520312774506326239578318016984801869478851843"
    "85861560789112949495459501737958331952853208805511"
    "12540698747158523863050715693290962295227443043557"
    "66896648950445244523161731856403098711121722383113"
    "62229893423380308135336276614282806444486645238749"
    "30358907296290491560440772390713810515859307960866"
    "70172427121883998797908792274921901699720888093776"
    "65727333001053367881220235421809751254540594752243"
    "52584907711670556013604839586446706324415722155397"
    "53697817977846174064955149290862569321978468622482"
    "83972241375657056057490261407972968652414535100474"
    "82166370484403199890008895243450658541227588666881"
    "16427171479924442928230863465674813919123162824586"
    "17866458359124566529476545682848912883142607690042"
    "24219022671055626321111109370544217506941658960408"
    "07198403850962455444362981230987879927244284909188"
    "84580156166097919133875499200524063689912560717606"
    "05886116467109405077541002256983155200055935729725"
    "71636269561882670428252483600823257530420752963450"
)

def digits_from_string(s):
    """Convert a string of digit characters to a list of integers."""
    return [int(ch) for ch in s if ch.isdigit()]

def max_sliding_window_product(digits, window_size):
    """Return the maximum product of any window_size consecutive digits."""
    best = 0
    for i in range(len(digits) - window_size + 1):
        product = 1
        for d in digits[i:i + window_size]:
            product *= d
        if product > best:
            best = product
    return best


digits = digits_from_string(DATA)
result = max_sliding_window_product(digits, 13)
print(f"\nStage 2 — Greatest product of 13 adjacent digits: {result}")


# =============================================================================
# STAGE 3: Optimized modular native code. Make it faster.
# ─────────────────────────────────────────────────────────
# LESSON: Two powerful optimizations, one trivial and one subtle:
#
#   OPTIMIZATION 1 — Zero skipping.
#     Any window containing a zero has a product of zero.
#     Skip forward past it immediately instead of multiplying through.
#     This isn't a micro-optimization — on digit data, zeros are ~10% of
#     digits. Every zero you detect early eliminates a full window of work.
#
#   OPTIMIZATION 2 — The "true" sliding window (division-based).
#     Instead of recomputing the product from scratch each window,
#     try to maintain a running product:
#       new_product = old_product / exiting_digit * entering_digit
#     This is O(1) per step vs O(window_size) per step.
#
#     CATCH: Division doesn't work when the exiting digit is 0.
#     So we must track the zero count in the current window.
#     When zero_count > 0, the product is 0 and we skip multiplying.
#     When zero_count drops to 0, recompute from scratch once.
#
#   This is a good lesson about the gap between "theoretically O(n)" and
#   "actually O(n) in practice given real data constraints."
# =============================================================================

import time
from functools import reduce

def max_sliding_window_product_optimized(digits, window_size):
    """
    O(n) sliding window with zero-aware running product.
    Avoids recomputing the full product on every step.
    """
    n = len(digits)
    if n < window_size:
        return 0

    best = 0
    zero_count = digits[:window_size].count(0)
    if zero_count == 0:
        current = reduce(lambda a, b: a * b, digits[:window_size])
    else:
        current = 0

    best = current

    for i in range(1, n - window_size + 1):
        outgoing = digits[i - 1]
        incoming = digits[i + window_size - 1]

        # Update zero count
        if outgoing == 0:
            zero_count -= 1
        if incoming == 0:
            zero_count += 1

        if zero_count > 0:
            current = 0
        elif outgoing == 0:
            # Recovering from a zero window — recompute
            current = reduce(lambda a, b: a * b, digits[i:i + window_size])
        else:
            current = current // outgoing * incoming

        if current > best:
            best = current

    return best


# ── Benchmark ─────────────────────────────────────────────────────────────────
import time

REPS = 50_000

t0 = time.perf_counter()
for _ in range(REPS):
    r1 = max_sliding_window_product(digits, 13)
t1 = time.perf_counter()
for _ in range(REPS):
    r2 = max_sliding_window_product_optimized(digits, 13)
t2 = time.perf_counter()

print(f"\nStage 3 — Greatest product of 13 adjacent digits: {r2}")
print(f"\nBenchmark ({REPS:,} runs each):")
print(f"  Stage 2 (recompute each window): {(t1-t0)*1000:.2f} ms")
print(f"  Stage 3 (running product):       {(t2-t1)*1000:.2f} ms")
print()
print("  KEY INSIGHT 1: Zero-skipping is not just a speedup — it changes")
print("  the fundamental character of the computation.")
print("  KEY INSIGHT 2: Maintaining a running value and sliding it forward")
print("  is a pattern that appears in dozens of real-world algorithms")
print("  (stock price windows, network packet analysis, audio processing).")
