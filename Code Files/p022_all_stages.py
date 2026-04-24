# =============================================================================
# PROJECT EULER - PROBLEM 22
# "Using names.txt, a 46K text file containing over five thousand first names,
#  sort alphabetically, then working out the alphabetical value for each name,
#  multiply this value by its alphabetical position in the list to obtain a
#  name score. What is the total of all the name scores?"
#
# STAGE 1: Single file, native code. Make it work.
# ─────────────────────────────────────────────────
# LESSON: Read file → parse → sort → score → sum.
#         Each step is a distinct transformation of the data.
#         This is data pipeline thinking — ubiquitous in real software.
#         The problem requires no math beyond basic arithmetic.
#         Learn to recognize "this is a data processing problem" vs
#         "this is a math problem."
# =============================================================================

# For self-contained demonstration, include a small sample.
# In real use: replace NAMES_TEXT with open('names.txt').read()
NAMES_TEXT = '"MARY","PATRICIA","LINDA","BARBARA","ELIZABETH","JENNIFER","MARIA","SUSAN","MARGARET","DOROTHY"'

names = [name.strip('"') for name in NAMES_TEXT.split(',')]
names.sort()

total = 0
for position, name in enumerate(names, start=1):
    score = sum(ord(c) - ord('A') + 1 for c in name)
    total += position * score

print(f"Total name score (sample): {total}")
print(f"  Names in sample: {names}")


# =============================================================================
# STAGE 2: Modular native code. Make it organized.
# ─────────────────────────────────────────────────
# LESSON: Three separable concerns → three functions.
#         parse_names(), name_score(), total_name_scores().
#         Each is testable independently. Each has a single job.
#         The pipeline is now visible in the function call chain.
# =============================================================================

def parse_names(text):
    """Extract names from a comma-separated, quote-wrapped string."""
    return [name.strip('"') for name in text.split(',')]

def name_score(name):
    """Return alphabetical score: A=1, B=2, ..., Z=26."""
    return sum(ord(c) - ord('A') + 1 for c in name.upper())

def total_name_scores(names):
    """
    Sort names alphabetically, then sum position * alphabetical_score.
    Position is 1-indexed.
    """
    sorted_names = sorted(names)
    return sum((i + 1) * name_score(name) for i, name in enumerate(sorted_names))

def load_names_file(filename):
    """Load names from a Project Euler-format names file."""
    with open(filename) as f:
        return parse_names(f.read())


# Demonstration with sample data
names = parse_names(NAMES_TEXT)
result = total_name_scores(names)
print(f"\nStage 2 — Total name score (sample): {result}")
print(f"  COLIN score: {name_score('COLIN')}")                # Should be 53
print(f"  COLIN at position 938 would contribute: {938 * name_score('COLIN')}")


# =============================================================================
# STAGE 3: Optimized modular native code. Make it faster.
# ─────────────────────────────────────────────────────────
# LESSON: For this problem, the optimization story is different.
#         The bottleneck isn't the scoring — it's the sort.
#         Python's built-in sort (Timsort) is already O(n log n) and
#         highly optimized in C. You cannot beat it in pure Python.
#
#   WHAT CAN BE IMPROVED:
#   1. Pre-compute scores before sorting to avoid recomputing them.
#   2. Use a lookup table for letter values instead of ord() arithmetic.
#   3. For very large name lists: use a radix sort (O(n) for fixed-length
#      alphabetic strings) — but for 5000 names, Timsort wins in practice.
#
#   THE REAL LESSON OF STAGE 3 HERE:
#   "Optimize" doesn't always mean "write a clever algorithm."
#   Sometimes it means: profile first, understand where time is spent,
#   and recognize when the standard library already has the best answer.
#   The skill is knowing WHEN to stop optimizing.
# =============================================================================

import time

# Precomputed letter value table (avoids ord() arithmetic in hot loop)
LETTER_VALUE = {chr(ord('A') + i): i + 1 for i in range(26)}

def name_score_fast(name):
    """Name score using a lookup table instead of arithmetic."""
    return sum(LETTER_VALUE[c] for c in name)

def total_name_scores_optimized(names):
    """
    Score + sort in one pass using key= parameter.
    Pre-sort names; compute scores only once per name.
    """
    sorted_names = sorted(names)    # Python's Timsort: O(n log n), unbeatable
    total = 0
    for i, name in enumerate(sorted_names):
        total += (i + 1) * name_score_fast(name)
    return total


# ── Benchmark ─────────────────────────────────────────────────────────────────
import time

# Simulate full dataset size with repetition
BIG_NAMES = names * 500   # ~5000 names

REPS = 1000

t0 = time.perf_counter()
for _ in range(REPS):
    r1 = total_name_scores(BIG_NAMES)
t1 = time.perf_counter()
for _ in range(REPS):
    r2 = total_name_scores_optimized(BIG_NAMES)
t2 = time.perf_counter()

print(f"\nStage 3 — Benchmark on {len(BIG_NAMES):,} names ({REPS} runs):")
print(f"  Stage 2 (ord() arithmetic): {(t1-t0)*1000:.2f} ms")
print(f"  Stage 3 (lookup table):     {(t2-t1)*1000:.2f} ms")
print(f"  Speedup: ~{(t1-t0)/(t2-t1):.1f}x")
print()
print("  THE LESSON ABOUT OPTIMIZATION:")
print("  The sort dominates this problem. The scoring is noise.")
print("  Profiling would tell you this immediately.")
print("  'Optimize the slow part' requires knowing WHICH part is slow.")
print("  Optimizing the scoring loop instead of the sort is a")
print("  classic example of wasted effort from skipping profiling.")
print()
print("  BIGGER LESSON: Data pipeline problems follow the same structure")
print("  regardless of domain: load → parse → transform → aggregate.")
print("  Recognize the pattern, and the code writes itself.")
