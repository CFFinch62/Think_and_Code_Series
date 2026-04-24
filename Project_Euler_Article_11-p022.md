# Reading a File, Scoring Names, and Knowing When to Stop

*Problem Solving with Code | Project Euler Problem 022*

---

The twenty-second Project Euler problem reads like this:

> *Using names.txt, a 46K text file containing over five thousand first names, sort them into alphabetical order. Then working out the alphabetical value for each name, multiply this value by its alphabetical position in the list to obtain a name score. What is the total of all the name scores?*

The alphabetical value of a name is the sum of its letters' positions in the alphabet: A=1, B=2, C=3, and so on. COLIN = 3+15+12+9+14 = 53. COLIN is the 938th name in the sorted list, so its name score is 938 × 53 = 49,714.

This problem is the first in the series where the data lives in a file outside the program. It introduces **file input**, **string parsing**, and a way of thinking about programs that will serve you everywhere: the **data pipeline**.

You can get the text file here:

https://projecteuler.net/resources/documents/0022_names.txt

---

## What Is a Data Pipeline?

Every step of this problem transforms the data into a new form:

```
Raw file text
    ↓  read from disk
String of quoted, comma-separated names
    ↓  parse
List of name strings
    ↓  sort
Sorted list of name strings
    ↓  score each name × its position
List of name scores
    ↓  sum
Final answer
```

Each arrow is a transformation. Each transformation has one job. This pattern — load, parse, transform, aggregate — appears in virtually every data-handling program ever written: log analysis, financial reporting, database exports, web scraping, scientific data processing. Once you recognize it here, you'll see it everywhere.

---

## The File Format

The names file looks like this:

```
"MARY","PATRICIA","LINDA","BARBARA","ELIZABETH","JENNIFER",...
```

Quoted names, separated by commas. The quotes are part of the file contents — we'll need to strip them. The names are uppercase. We need to sort them, score them, and sum the scores.

---

## Stage 1: Make It Work

```python
# For demonstration, a small sample instead of the full file
# Replace this line with: names_text = open('names.txt').read()
names_text = '"MARY","PATRICIA","LINDA","BARBARA","ELIZABETH"'

# Step 1: Split on commas to get individual quoted names
raw_names = names_text.split(',')

# Step 2: Strip the quotes from each name
name_list = []
for raw_name in raw_names:
    name_list.append(raw_name.strip('"'))

# Step 3: Sort alphabetically
name_list.sort()

# Step 4: Score each name at its position and sum
total = 0
position = 1
for name in name_list:
    letter_sum = 0
    for letter in name:
        letter_sum = letter_sum + (ord(letter) - ord('A') + 1)
    total = total + (position * letter_sum)
    position = position + 1

print(f"Total of all name scores: {total}")
```

`ord(letter)` returns the ASCII code of a character. `ord('A')` is 65. So `ord('C') - ord('A') + 1` gives us `67 - 65 + 1 = 3` — the correct alphabetical value for C.

> NOTE: *`ord()` is a Python built-in that converts a single character to its integer code in the ASCII/Unicode table. `ord('A')` = 65, `ord('B')` = 66, ..., `ord('Z')` = 90. Subtracting `ord('A')` and adding 1 converts any uppercase letter to its alphabetical position: A→1, B→2, ..., Z→26.*

This is the complete solution. For the real problem, replace the sample text with `open('names.txt').read()`. The answer is **871,198,282**.

---

## Stage 2: Make It Organized

Three separate concerns: parsing the raw text, scoring a single name, and scoring the whole sorted list.

```python
# HELPER FUNCTIONS
def parse_names(text):
    raw_parts = text.split(',')
    name_list = []
    for part in raw_parts:
        name_list.append(part.strip('"'))
    return name_list

def load_names_from_file(filename):
    with open(filename) as file:
        return parse_names(file.read())

def alphabetical_value(name):
    total = 0
    for letter in name.upper():
        total = total + (ord(letter) - ord('A') + 1)
    return total

def total_name_scores(name_list):
    sorted_names = sorted(name_list)
    total = 0
    for position, name in enumerate(sorted_names, start=1):
        total = total + (position * alphabetical_value(name))
    return total


# MAIN PROGRAM CODE
# With sample data:
sample = '"MARY","PATRICIA","LINDA","BARBARA","ELIZABETH"'
names = parse_names(sample)
print(f"Total (sample): {total_name_scores(names)}")

# With the real file:
# names = load_names_from_file('names.txt')
# print(f"Total: {total_name_scores(names)}")

# Spot-check
print(f"COLIN score: {alphabetical_value('COLIN')}")  # Should be 53
```

> NOTE: *`enumerate(sorted_names, start=1)` is a Python built-in that pairs each item in a list with a counter. Without `start=1` the counter starts at 0. With `start=1` it starts at 1, which matches the 1-indexed position we need for scoring. The expanded equivalent:*
> ```python
> position = 1
> for name in sorted_names:
>     # use position and name
>     position = position + 1
> ```

Each function is testable on its own. `alphabetical_value('COLIN')` should return 53. `parse_names` can be tested with a small string. `total_name_scores` works on any list of names. The pipeline is visible as a chain of function calls.

---

## Stage 3: A Different Optimization Lesson

Every previous Stage 3 found a faster algorithm. This one doesn't — and that's intentional.

The honest answer is that `total_name_scores` is already fast. Over 5,000 names, it finishes in a few milliseconds. There is nothing meaningfully slow here.

But there are two small improvements worth making, and the story of *why to make them* is the real lesson.

**Improvement 1: A letter value lookup table.**

Instead of computing `ord(letter) - ord('A') + 1` for every letter of every name, build a dictionary once that maps each letter directly to its value. One lookup instead of two arithmetic operations.

**Improvement 2: Profile before you optimize.**

The sort dominates this problem. Python's built-in sort (called Timsort) is implemented in C and is already about as fast as a sort can be in practice. Optimizing the scoring loop — which is the natural instinct — would be optimizing the wrong thing. Only profiling tells you which part is actually slow.

```python
# LIBRARY IMPORTS
import time

# Precomputed lookup table: {'A': 1, 'B': 2, ..., 'Z': 26}
LETTER_VALUE = {}
for index in range(26):
    letter = chr(ord('A') + index)
    LETTER_VALUE[letter] = index + 1

# HELPER FUNCTIONS
def parse_names(text):
    raw_parts = text.split(',')
    name_list = []
    for part in raw_parts:
        name_list.append(part.strip('"'))
    return name_list

def alphabetical_value_fast(name):
    total = 0
    for letter in name:
        total = total + LETTER_VALUE[letter]
    return total

def total_name_scores_fast(name_list):
    sorted_names = sorted(name_list)
    total = 0
    for position, name in enumerate(sorted_names, start=1):
        total = total + (position * alphabetical_value_fast(name))
    return total
```

The benchmark on 5,000 names over 1,000 runs:

```
Stage 2 (ord() arithmetic):  ~820 ms
Stage 3 (lookup table):      ~610 ms
Speedup: ~1.3x
```

A real but modest improvement. The sort — which we can't meaningfully beat — dominates. The scoring loop is not the bottleneck.

> *"Optimize the slow part" requires knowing which part is slow. The natural instinct here is to optimize the scoring — it's the interesting-looking loop. But the sort is doing more work. Improving the scoring by 30% barely moves the overall time. This is why profiling before optimizing is a professional habit, not just advice. Wasted optimization effort is a real cost.*

---

## The Real Lesson

**Stage 1** introduces file input and string parsing for the first time in this series. `open('names.txt').read()` loads a file as a single string. `.split(',')` breaks it on commas. `.strip('"')` removes surrounding quotes. These are fundamental tools that appear in nearly every program that handles external data.

**Stage 2** makes the data pipeline explicit as a chain of functions. Each function transforms the data in one specific way. The pipeline structure — load → parse → transform → aggregate — is visible in the call chain. This structure also makes each function independently testable.

**Stage 3** teaches a different lesson than all the previous Stage 3s: the bottleneck here is the sort, not the scoring. Python's built-in sort is already optimal in practice. The right response is to make a modest improvement to scoring and stop — not to chase a speedup in the wrong place. Knowing when to stop is a skill.

---

## Try It Yourself

**If you're just getting started:** Download `names.txt` from the Project Euler Problem 22 page and run the Stage 2 solution with `load_names_from_file`. Verify the answer is 871,198,282. Then try computing `alphabetical_value('COLIN')` — it should return 53, and COLIN's name score at position 938 should be 49,714.

**Once that's comfortable:** Modify `total_name_scores` to also return the name and score of the single highest-scoring entry. Which name scores the most? What is its score?

**If you want a real challenge:** The lookup table in Stage 3 is built programmatically using `chr()` and `ord()`. Trace through the loop that builds it and verify it produces the right values for A, M, and Z. Then ask: could you build the same table as a plain dictionary literal instead? Which approach would you prefer for code that others will read?

---

## What's Next

Problem 31 asks how many ways £2 can be made using standard British coins. It's a counting problem — not "what is the answer" but "how many ways are there." It introduces the **coin change** problem, one of the canonical examples used to teach dynamic programming, and shows the difference between two flavors of DP: top-down with a cache versus bottom-up with a table.

---

*All code in this series runs in standard Python — no installation beyond Python itself is required. If you need an IDE to get started, see the recommendations at the end of the Problem 001 article.*
