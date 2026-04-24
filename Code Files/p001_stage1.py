# =============================================================================
# PROJECT EULER - PROBLEM 1
# "Find the sum of all the multiples of 3 or 5 below 1000."
#
# STAGE 1: Single file, native code. Make it work.
# ─────────────────────────────────────────────────
# Goal: correct answer, nothing else. No imports. No helpers. No cleverness.
# Just a direct translation of the problem into code.
#
# LESSON: Read the problem literally. Write the literal solution first.
#         A loop that checks every number is boring — and correct.
#         Boring and correct beats clever and wrong every time.
# =============================================================================

total = 0

for n in range(1000):
    if n % 3 == 0 or n % 5 == 0:
        total += n

print(f"Sum of multiples of 3 or 5 below 1000: {total}")
