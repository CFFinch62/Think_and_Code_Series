# Principles, Patterns, and Concepts
## A Reference Guide from the Project Euler Teaching Series

*"Problem Solving with Code"*

---

This document collects the ideas that appeared across the series — not as a textbook, but as a reference card. When you're working on a new problem and something feels familiar but you can't quite name it, this is where you look. Read it once now to get the lay of the land. Come back to individual sections when the need arises.

The concepts are organized into four groups: **Python**, **Mathematics**, **Computer Science**, and **Problem-Solving Habits**. All four matter. The last one matters most.

---

## PART ONE: Python Concepts

### Data Types

**`int`** — whole numbers of any size. Python integers do not overflow. `2 ** 99` is computed exactly.

**`str`** — sequences of characters. A string `"1234"` contains the characters `'1'`, `'2'`, `'3'`, `'4'` — not the number 1234. Use `int(character)` to convert.

**`list`** — ordered, mutable sequences. Use `list.append(value)` to add items. Access by index: `my_list[0]` is the first item, `my_list[-1]` is the last.

**`dict`** — key-value pairs. `cache[13] = 10` stores the value 10 at key 13. `cache[13]` retrieves it. Lookup is O(1) — constant time regardless of how many items are stored.

**`bool`** — `True` or `False`. The result of comparison operators (`==`, `!=`, `<`, `>`, `<=`, `>=`) and logical operators (`and`, `or`, `not`).

---

### Control Flow

**`for` loop** — iterates over a sequence. `for item in my_list` gives you each item in order. `for i in range(n)` gives you integers 0 through n-1.

**`while` loop** — repeats as long as a condition is true. Use when the number of iterations isn't known in advance (Collatz sequence, prime factoring).

**`if / elif / else`** — conditional branches. Only one branch executes.

**`break`** — exit a loop immediately. Useful for early termination once an answer is found.

**`continue`** — skip to the next iteration without executing the rest of the loop body.

**`return`** — exit a function and send a value back to the caller. A function with no `return` statement returns `None`.

---

### Functions

**Defining a function:**
```python
def function_name(parameter_one, parameter_two):
    # body
    return result
```

**Why functions matter:** A function packages a piece of logic under a name. Once packaged, you can call it without re-reading it. You test it once. You trust it after that. The name is documentation.

**Scope:** Variables defined inside a function are local to that function. Variables defined outside all functions are module-level and accessible everywhere in the file.

**Default parameters:** `def function(value, limit=1000)` — `limit` has a default value and is optional when calling.

---

### Built-in Functions Worth Knowing

| Function | What it does | Example |
|---|---|---|
| `len(x)` | Number of items in x | `len([1,2,3])` → 3 |
| `range(n)` | Integers 0 to n-1 | `list(range(5))` → [0,1,2,3,4] |
| `range(a,b)` | Integers a to b-1 | `list(range(2,5))` → [2,3,4] |
| `range(a,b,step)` | Integers a to b-1, by step | `list(range(1,10,2))` → [1,3,5,7,9] |
| `int(x)` | Convert to integer | `int("7")` → 7 |
| `str(x)` | Convert to string | `str(42)` → "42" |
| `ord(c)` | ASCII code of character | `ord('A')` → 65 |
| `chr(n)` | Character from ASCII code | `chr(65)` → 'A' |
| `abs(x)` | Absolute value | `abs(-5)` → 5 |
| `min(a,b)` | Smaller of two values | `min(3,7)` → 3 |
| `max(a,b)` | Larger of two values | `max(3,7)` → 7 |
| `sum(iterable)` | Sum of all items | `sum([1,2,3])` → 6 |
| `sorted(iterable)` | New sorted list | `sorted([3,1,2])` → [1,2,3] |
| `enumerate(iterable, start=0)` | Pairs each item with its index | see below |
| `reversed(iterable)` | Iterate in reverse order | `list(reversed([1,2,3]))` → [3,2,1] |

`enumerate` example:
```python
for position, name in enumerate(['ALICE', 'BOB', 'CAROL'], start=1):
    print(position, name)
# 1 ALICE
# 2 BOB
# 3 CAROL
```

---

### String Operations

| Operation | Meaning | Example |
|---|---|---|
| `s[i]` | Character at index i | `"hello"[1]` → 'e' |
| `s[start:end]` | Slice from start up to (not including) end | `"hello"[1:3]` → 'el' |
| `s[::-1]` | Reversed string | `"hello"[::-1]` → 'olleh' |
| `s.split(',')` | Split on delimiter | `"a,b,c".split(',')` → ['a','b','c'] |
| `s.strip('"')` | Remove leading/trailing character | `'"MARY"'.strip('"')` → 'MARY' |
| `s.isdigit()` | True if all characters are digits | `"123".isdigit()` → True |
| `s.upper()` | Uppercase version | `"hello".upper()` → 'HELLO' |
| `f"text {variable}"` | f-string: embed variable in string | `f"n={7}"` → 'n=7' |

---

### Arithmetic Operators

| Operator | Meaning | Example |
|---|---|---|
| `+` `-` `*` | Add, subtract, multiply | `3 * 4` → 12 |
| `//` | Integer (floor) division | `17 // 5` → 3 |
| `%` | Modulo (remainder) | `17 % 5` → 2 |
| `**` | Exponentiation | `2 ** 10` → 1024 |
| `/` | Float division | `17 / 5` → 3.4 |

**Divisibility test:** `n % d == 0` means d divides n evenly.
**Parity test:** `n % 2 == 0` means n is even.

---

### Useful Standard Library Modules

**`math`**
```python
import math
math.isqrt(n)    # Integer square root — floor of sqrt(n), exact
math.sqrt(n)     # Float square root
math.comb(n, k)  # Binomial coefficient C(n,k) = n! / (k! * (n-k)!)
math.inf         # Infinity — useful as an initial "best so far" value
```

**`time`**
```python
import time
t0 = time.perf_counter()
# ... code to benchmark ...
t1 = time.perf_counter()
print(f"Elapsed: {(t1 - t0) * 1000:.2f} ms")
```

**`heapq`**
```python
from heapq import heappush, heappop
queue = []
heappush(queue, (cost, row, col))   # Add item; heap stays sorted by first element
cost, row, col = heappop(queue)     # Remove and return smallest item
```

**`functools`**
```python
from functools import lru_cache
@lru_cache(maxsize=None)
def expensive_function(n):
    # Result is cached after first call with any given n
    ...
```

---

## PART TWO: Mathematics

### Divisibility and Primes

**Divisor:** d is a divisor of n if n % d == 0. Also called a factor.

**Prime number:** a number greater than 1 with no divisors other than 1 and itself. The first primes: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29...

**Composite number:** a number with at least one divisor other than 1 and itself. Every composite number has a prime factorization.

**Fundamental Theorem of Arithmetic:** Every integer greater than 1 has a unique prime factorization. 12 = 2 × 2 × 3. This is the only way to write 12 as a product of primes.

**Square root bound:** If n has no prime divisor ≤ √n, then n is prime. This is why trial division only needs to check up to sqrt(n).

**Why:** If n = a × b where a ≤ b, then a × a ≤ a × b = n, so a ≤ √n. At least one factor must be ≤ √n.

---

### Modular Arithmetic

**Modulo:** `n % m` gives the remainder when n is divided by m.
- 17 % 5 = 2 (because 17 = 3×5 + 2)
- 20 % 4 = 0 (because 20 = 5×4 + 0 — evenly divisible)
- Any even number % 2 = 0. Any odd number % 2 = 1.

**Common uses:**
- Test divisibility: `n % d == 0`
- Cycle detection: `step % period == 0`
- Digit extraction: `n % 10` gives the last digit; `n // 10` removes it

---

### Arithmetic Series

Sum of integers 1 through n: **n × (n + 1) / 2**

Sum of multiples of k below limit: count multiples, use the arithmetic series formula on the count.

The general pattern: when adding up a sequence with a fixed step size, there is usually a formula. Finding it converts O(n) work into O(1).

---

### Combinatorics

**Factorial:** n! = n × (n-1) × (n-2) × ... × 2 × 1. The number of ways to arrange n distinct items in order.
- 0! = 1 by definition
- 5! = 120

**Binomial coefficient C(n, k):** The number of ways to choose k items from a set of n, where order does not matter.
- C(n, k) = n! / (k! × (n-k)!)
- Read as "n choose k"
- `math.comb(n, k)` in Python

**Lattice paths:** The number of paths from the top-left to the bottom-right of an n×n grid, moving only right or down, is C(2n, n).

**Pascal's Triangle:** Row n of Pascal's Triangle contains C(n,0), C(n,1), ..., C(n,n). Each entry is the sum of the two entries above it. The center of row 2n is C(2n, n) — the answer to the lattice paths problem.

---

### Sequences

**Fibonacci sequence:** 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, ...
Each term is the sum of the two before it. Appears in nature, art, and algorithm analysis.

**Collatz sequence:** Starting from n, apply n/2 if even, 3n+1 if odd, until reaching 1.
Conjectured (but unproven) to reach 1 for every positive starting integer.

**Geometric sequence:** Each term is the previous term multiplied by a fixed ratio. Powers of 2 (1, 2, 4, 8, 16, ...) are geometric. Their sums grow exponentially.

---

## PART THREE: Computer Science

### Algorithm Analysis

**Time complexity:** How the running time of an algorithm grows as the input size n grows.

| Notation | Name | What it means | Example |
|---|---|---|---|
| O(1) | Constant | Same time regardless of n | Dictionary lookup |
| O(log n) | Logarithmic | Doubles n, adds one step | Binary search |
| O(n) | Linear | Time grows with n | Single loop |
| O(n log n) | Linearithmic | Slightly worse than linear | Sorting (Timsort) |
| O(n²) | Quadratic | Double n, quadruple time | Nested loops |
| O(n√n) | — | Between linear and quadratic | Trial division over n numbers |
| O(2ⁿ) | Exponential | Double time with each added item | Brute force path enumeration |

**The practical meaning:** O(1) and O(log n) are fast at any scale. O(n) and O(n log n) scale well. O(n²) becomes slow around n = 100,000. O(2ⁿ) is usable only for tiny n — at n=100 it is computationally impossible.

---

### Core Algorithm Patterns

**Trial division:** Test whether n is prime by dividing by every integer up to √n. O(√n) per number.

**The Sieve of Eratosthenes:** Find all primes up to a limit by marking composites in bulk. O(n log log n) total — nearly linear. For large limits, dramatically faster than trial division.

**Sliding window:** Maintain a fixed-size frame over a sequence, updating it one position at a time rather than recomputing from scratch. Turns O(n × window_size) into O(n).

**Memoization (top-down DP):** Cache the result of every function call by its arguments. Before computing, check the cache. After computing, store the result. Turns O(2ⁿ) recursive calls into O(n) calls when subproblems overlap.

**Dynamic programming — bottom-up:** Build a table of subproblem solutions starting from the smallest cases, combining them into larger ones. No recursion. No function call overhead. Dependency order must be determined in advance.

**When to use top-down vs. bottom-up:**
- Top-down: when the recursive structure is clear, when not all subproblems are needed, when the problem is first being understood
- Bottom-up: when all subproblems will be needed, when recursion depth is a concern, when maximum performance is required

**Dijkstra's algorithm:** Find the minimum-cost path from a source node to a destination in a weighted graph with non-negative edge weights. Uses a min-heap priority queue. Processes nodes in order of their current known cost. Once a node is popped, its cost is final.

---

### Data Structures

**List (array):** Ordered sequence. O(1) access by index. O(n) search. O(1) append to end.

**Dictionary (hash map):** Key-value pairs. O(1) average case for lookup, insert, and delete. The go-to structure for caches, frequency counts, and fast lookup.

**Min-heap (priority queue):** Always gives you the smallest item on pop. O(log n) push and pop. Used in Dijkstra's algorithm to always process the lowest-cost frontier node next.

**bytearray:** A compact list of integers, each between 0 and 255. More memory-efficient than a list of booleans for the sieve.

---

### Design Principles

**Separation of concerns:** Each function should do one thing. A function that loads data, processes it, and prints results is three functions pretending to be one.

**Single responsibility:** A function named `max_window_product` should compute a maximum window product. It should not also parse input, handle file I/O, or print results.

**Magic numbers:** A number appearing in code without explanation (`for i in range(13)`) is a magic number. Name it (`WINDOW_SIZE = 13`). Names are documentation. They tell the reader *why*, not just *what*.

**General vs. specific:** A function that solves Problem 8 specifically is less valuable than a function that computes max window product for any sequence and window size. Write for reuse when the generalization costs nothing.

**Brute force first:** A correct slow solution is worth more than an incorrect fast one. Write the naive version first. Test it. Know the expected answer. Then optimize with confidence.

---

### The Data Pipeline Pattern

Many programs are fundamentally transformations of data from one form to another:

```
Raw input  →  Parse  →  Transform  →  Aggregate  →  Output
```

Each arrow is a function. Each function takes one form of data and produces another. Naming each transformation makes the pipeline visible and each step independently testable.

Examples from this series:
- P022: File text → name list → sorted name list → scores → sum
- P083: Matrix file → parsed matrix → graph → shortest path → answer

---

## PART FOUR: Problem-Solving Habits

These are not Python rules or math theorems. They are habits — ways of approaching problems that consistently produce better outcomes than their opposites.

---

**Read the problem twice before writing any code.**
The first reading tells you what the problem is. The second reading catches the edge cases, constraints, and definitions that the first reading glossed over. Most bugs in competitive programming are in the problem statement, not the code.

---

**Make it work before you make it fast.**
A slow correct answer is infinitely more useful than a fast wrong one. Stage 1 always comes before Stage 3. The brute force version verifies your understanding of the problem and gives you a known-correct result to test the optimized version against.

---

**Test with small cases you can verify by hand.**
Before running against a million inputs, run against 10. Check 2×2 lattice paths (should be 6). Check prime factors of 12 (should be [2,2,3]). If the small case is wrong, the large case is certainly wrong too. If the small case is right, you have confidence.

---

**Name things clearly.**
`number` beats `n`. `window_size` beats `w`. `best_length` beats `bl`. The computer doesn't care about names. You do. Your future self at 11pm does. Code is read far more often than it is written.

---

**Look for patterns before coding.**
Does this problem have overlapping subproblems? (Memoize.) Does it ask you to find maximum/minimum in a sequence? (Sliding window or DP.) Does it count paths or combinations? (Combinatorics, Pascal's Triangle.) Pattern recognition is the skill that separates experienced programmers from beginners, and it is entirely learnable.

---

**Understand why the naive approach is slow before optimizing it.**
The Sieve beats trial division not because "it's faster" but because it shares work across all numbers. Dijkstra beats brute force not because "it's clever" but because it exploits the greedy property of minimum-cost paths. Understanding *why* an optimization works is what lets you invent new ones.

---

**Profile before optimizing.**
Optimize the bottleneck, not the interesting-looking code. In P022, the natural impulse is to optimize the scoring loop. The sort dominates. Optimizing the wrong part wastes effort and produces no measurable improvement.

---

**Boring and correct beats clever and wrong.**
Explicit multi-line code that works is better than a compact one-liner that has a subtle bug. Compactness is not a virtue. Clarity is. Write for the reader, even when the reader is yourself six months from now.

---

**When you find a result that seems wrong, question your assumptions.**
The code didn't misunderstand the problem. You might have. Before assuming a bug, re-read the problem statement. Check the edge cases. Verify your brute force answer against the expected result by hand.

---

**Recognize that stopping is a skill.**
Not every problem needs a Stage 3. P022's bottleneck is the sort, which Python already handles optimally. The appropriate response was a modest improvement and then stopping. Knowing when you've reached diminishing returns — when further optimization costs more than it saves — is part of professional judgment.

---

## Quick Reference: Which Algorithm for Which Problem?

| When you need to... | Consider... |
|---|---|
| Test if a single number is prime | Trial division — `is_prime(n)` |
| Find all primes up to a large limit | Sieve of Eratosthenes |
| Find prime factors of a number | Trial division with shrinking remainder |
| Find max/min of a fixed-size window over a sequence | Sliding window |
| Count combinations summing to a target | Bottom-up DP (coin change table) |
| Find max/min path in a triangle or grid (fixed direction) | Bottom-up DP |
| Find max/min path in a grid (any direction) | Dijkstra's algorithm |
| Count lattice paths in a grid (right/down only) | C(2n, n) or Pascal's Triangle DP |
| Avoid recomputing expensive recursive results | Memoization (`@lru_cache` or manual dict) |
| Process external data (files, CSV, quoted strings) | Data pipeline: load → parse → transform → aggregate |
| Sum up an arithmetic sequence | Formula: n × (n+1) / 2, or variant |

---

*This reference was built from the Project Euler Teaching Series, "Problem Solving with Code." The series covers Problems 001, 002, 003, 004, 008, 010, 014, 015, 018, 022, 031, 067, 081, and 083.*
