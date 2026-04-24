# Routes, Recursion, and a Formula Hidden in Plain Sight

*Problem Solving with Code | Project Euler Problem 015*

---

The fifteenth Project Euler problem reads like this:

> *Starting in the top left corner of a 2×2 grid, and only being able to move right and down, there are exactly 6 routes to the bottom right corner. How many such routes are there through a 20×20 grid?*

Six routes through a 2×2 grid. That's easy enough to verify by drawing them out. But a 20×20 grid? The answer turns out to be **137,846,528,640** — over 137 billion routes. We can't draw those.

This problem teaches three things in sequence: recursion, memoization applied to recursion, and a mathematical formula that makes the whole thing collapse to a single calculation. Each stage reveals something the previous one couldn't show. You need to see all three.

---

## Understanding the Grid

A 2×2 grid has intersections — points where paths cross. There are 3×3 = 9 intersections. You start at the top-left and end at the bottom-right. At every intersection, you can only go right or down. The 6 routes through a 2×2 grid look like this:

```
Start → → ↓       Start → ↓ →       Start → ↓ ↓
        ↓                 ↓ →               →
        End               End               End

Start ↓ → →       Start ↓ → ↓       Start ↓ ↓ →
      ↓                   ↓ →               → →
      End                 End               End
```

For a 20×20 grid, the intersections form a 21×21 array of points. You start at position (0, 0) — top left — and need to reach position (20, 20) — bottom right.

---

## Stage 1: Make It Work — And Hit a Wall

The recursive approach reads almost exactly like the problem statement: the number of routes from any point is the number of routes going right plus the number of routes going down. When you reach an edge — the rightmost column or the bottom row — there's only one way to go, so there's exactly one route from there.

```python
def count_routes(column, row, grid_size):
    # Reached the right edge — only one way to go: straight down
    if column == grid_size:
        return 1
    # Reached the bottom edge — only one way to go: straight right
    if row == grid_size:
        return 1
    # Otherwise: routes going right + routes going down
    return count_routes(column + 1, row, grid_size) + count_routes(column, row + 1, grid_size)


# A small grid to demonstrate — 20x20 takes too long without memoization
result = count_routes(0, 0, 10)
print(f"Routes through a 10×10 grid: {result}")
print("(20×20 without memoization would take years)")
```

This correctly finds routes through a 10×10 grid. For a 20×20 grid — don't try it. Without optimization this function makes roughly 2^40 recursive calls. At a billion calls per second, that's over a thousand seconds.

Why so slow? The same sub-problem gets computed over and over. The number of routes from position (5, 5), for example, gets computed once for every path that passes through (5, 5) from the top-left. That's a lot of identical work.



> NOTE:  *There's a second problem lurking alongside the repeated work: memory. Every recursive call adds a frame to the call stack — Python has to remember where it was so it can return to the right place when the deeper call finishes. For a 20×20 grid, paths can be up to 40 steps deep, which means up to 40 nested calls on the stack at once. That's manageable. But if you experiments with larger grids — say, 500×500 — Python will hit its default recursion limit (typically 1,000 calls deep) and raise a `RecursionError`. Push further still, and the sheer number of stack frames can exhaust available memory entirely. The recursion limit exists precisely to prevent that. Memoization in Stage 2 solves the *time* problem; it doesn't change the memory problem, but the problem stops being interesting at that scale once the formula in Stage 3 is available.*

---

## Stage 2: Make It Organized — Add Memoization

The fix is exactly what we used in Problem 14: keep a cache of results already computed. This is so common in recursive problems that Python provides a built-in decorator — `@lru_cache` — that does the caching automatically.

```python
# LIBRARY IMPORTS
from functools import lru_cache

# HELPER FUNCTIONS
def count_grid_routes(grid_size):
    @lru_cache(maxsize=None)
    def routes_from(column, row):
        if column == grid_size:
            return 1
        if row == grid_size:
            return 1
        return routes_from(column + 1, row) + routes_from(column, row + 1)
    return routes_from(0, 0)


# MAIN PROGRAM CODE
result = count_grid_routes(20)
print(f"Routes through a 20×20 grid: {result}")
print(f"Verification — 2×2 grid: {count_grid_routes(2)}  (should be 6)")
```

> NOTE: *`@lru_cache(maxsize=None)` is a decorator — a Python feature that wraps a function with extra behavior. In this case it automatically caches every result: the first time `routes_from(5, 5)` is called, the result is computed and stored. Every subsequent call with the same arguments returns the stored result instantly. `lru_cache` is doing exactly what we did manually in Problem 14 — it just does it automatically.*
>
> *The manual equivalent would be creating a dictionary, checking it before computing, and storing the result after. `@lru_cache` handles all of that invisibly.*

With memoization, each unique (column, row) pair is computed exactly once. For a 20×20 grid there are 21×21 = 441 unique pairs. 441 computations instead of billions.

The answer: **137,846,528,640**.

---

## Stage 3: The Formula — And Why It Works

Stage 2 is fast and correct. Stage 3 asks: is there a formula?

Think about what every path through a 20×20 grid looks like. You start at (0,0) and end at (20,20). You take exactly 20 steps right and 20 steps down — always. Every path consists of exactly 40 steps total: 20 right-steps and 20 down-steps in some order.

So the question "how many routes are there?" is really the same as: **how many ways can you arrange 20 R's and 20 D's in a sequence of 40?**

That's a question combinatorics answers directly. Choose which 20 of the 40 positions will be right-steps. The remaining 20 are automatically down-steps. The number of ways to choose 20 positions from 40 is written C(40, 20) — "40 choose 20" — and calculated as:

```
C(40, 20) = 40! / (20! × 20!)
```

Python provides this calculation directly:

```python
# LIBRARY IMPORTS
import math

# HELPER FUNCTIONS
def grid_routes_formula(grid_size):
    total_steps = 2 * grid_size
    return math.comb(total_steps, grid_size)

def grid_routes_dp(grid_size):
    # Build a table where table[row][col] = routes from top-left to that cell
    table = []
    for row in range(grid_size + 1):
        table.append([1] * (grid_size + 1))

    for row in range(1, grid_size + 1):
        for col in range(1, grid_size + 1):
            table[row][col] = table[row - 1][col] + table[row][col - 1]

    return table[grid_size][grid_size]


# MAIN PROGRAM CODE
print(f"Formula:      {grid_routes_formula(20)}")
print(f"Table (DP):   {grid_routes_dp(20)}")
print(f"All three methods give: 137,846,528,640")
```

Both give the same answer. The formula is one function call. The table builds up the answer cell by cell.

**The Pascal's Triangle connection:**

Look at the table that `grid_routes_dp` builds. For a 3×3 grid it looks like this:

```
1  1  1  1
1  2  3  4
1  3  6  10
1  4  10 20
```

Each cell is the sum of the cell above it and the cell to its left — because routes arriving at any cell come either from above or from the left. Does this pattern look familiar? It's Pascal's Triangle, rotated 45 degrees. The answer to our 20×20 problem — C(40, 20) — is the center element of row 40 of Pascal's Triangle.

The memoized recursion in Stage 2 was building this table all along. We just couldn't see it until Stage 3 made it explicit.

---

## The Real Lesson

**Stage 1** introduces recursion — a function that solves a problem by calling itself on a smaller version of the same problem. The recursive solution reads almost exactly like the problem statement. It is correct. It is catastrophically slow without memoization because it recomputes the same subproblems billions of times.

**Stage 2** applies memoization, this time using Python's built-in `@lru_cache` decorator. The slowness disappears entirely. Each of the 441 unique positions is computed once. This is the same idea as Problem 14's manual cache — Python just handles it automatically.

**Stage 3** reveals that the answer is a single combinatorial formula — C(2n, n). Getting here required seeing Stage 1 and Stage 2 first. Stage 1 showed that paths are sequences of choices. Stage 2 showed that the table of subproblem answers is Pascal's Triangle. Stage 3 gives the formula a name and shows that Python can compute it directly.

> *You had to see all three stages to understand what C(40, 20) actually means. The formula didn't come from nowhere — it came from understanding the structure of the problem deeply enough to recognize it.*

---

## Try It Yourself

**If you're just getting started:** Run Stage 2 and verify the answer for a 2×2 grid (should be 6) and a 3×3 grid. For a 3×3 grid, can you manually draw all the routes and count them?

**Once that's comfortable:** The `grid_routes_dp` function builds a full table. Modify it to print the table for a 4×4 grid. Compare it to Pascal's Triangle — do you see the connection?

**If you want a real challenge:** `math.comb(40, 20)` gives the answer instantly. Look up what `math.comb` does under the hood. It computes C(n, k) = n! / (k! × (n-k)!). Can you implement your own version of `comb` without using `math.comb` or computing large factorials directly? (Hint: there's a way to compute it using only multiplication and division, stepping through the numerator and denominator together.)

---

## What's Next

Problems 18 and 67 are a deliberately paired set — the same type of problem at two different scales. Problem 18 can be solved by brute force. Problem 67 cannot — not even in principle. They exist to teach one lesson about the difference between brute force and dynamic programming more dramatically than any single problem could.

---

*All code in this series runs in standard Python — no installation beyond Python itself is required. If you need an IDE to get started, see the recommendations at the end of the Problem 001 article.*
