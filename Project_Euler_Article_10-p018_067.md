# The Problem That Cannot Be Brute Forced

*Problem Solving with Code | Project Euler Problems 018 & 067*

---

These two problems are presented together because Project Euler designed them as a pair. They share the same article, the same code, and — crucially — the same solution. But only one of them can be solved by brute force.

**Problem 18** reads:

> *Find the maximum total from top to bottom of the triangle below, moving to adjacent numbers on the row below at each step.*

The triangle has 15 rows.

**Problem 67** reads:

> *Find the maximum total from top to bottom in triangle.txt, a text file containing a triangle with one-hundred rows.*

Same problem. Different scale. The difference in scale makes all the difference in the world.

---

## The Triangle

Problem 18's triangle looks like this:

```
               75
              95 64
              17 47 82
             18 35 87 10
            20  4 82 47 65
           19  1 23 75  3 34
          88  2 77 73  7 63 67
         99 65  4 28  6 16 70 92
        41 41 26 56 83 40 80 70 33
      41 48 72 33 47 32 37 16 94 29
     53 71 44 65 25 43 91 52 97 51 14
    70 11 33 28 77 73 17 78 39 68 17 57
   91 71 52 38 17 14 91 43 58 50 27 29 48
  63 66  4 68 89 53 67 30 73 16 69 87 40 31
 4 62 98 27 23  9 70 98 73 93 38 53 60  4 23
```

Starting at 75 at the top, you move down through the triangle. At each step you can move to either of the two numbers directly below your current position. You want to find the path from top to bottom that produces the largest sum.

A path through this triangle has 15 numbers in it — one from each row.

---

## Before We Write Any Code: Why Does Scale Matter?

For 15 rows, how many paths are there?

At each row you make one binary choice: go left or go right. With 14 choices (rows 1 through 14), there are 2^14 = **16,384** possible paths. A computer can check all of them in a fraction of a second.

For 100 rows — Problem 67 — there are 2^99 possible paths. Written out, that's approximately:

```
633,825,300,114,114,700,748,351,602,688
```

That's 633 octillion paths. At one billion paths checked per second, evaluating all of them would take roughly 20 quadrillion years. The universe is about 14 billion years old.

Brute force is not an option for Problem 67. Not even close. We need an algorithm that scales with the size of the triangle, not with the number of paths through it.

---

## Stage 1: Brute Force — Problem 18 Only

```python
TRIANGLE = [
    [75],
    [95, 64],
    [17, 47, 82],
    [18, 35, 87, 10],
    [20,  4, 82, 47, 65],
    [19,  1, 23, 75,  3, 34],
    [88,  2, 77, 73,  7, 63, 67],
    [99, 65,  4, 28,  6, 16, 70, 92],
    [41, 41, 26, 56, 83, 40, 80, 70, 33],
    [41, 48, 72, 33, 47, 32, 37, 16, 94, 29],
    [53, 71, 44, 65, 25, 43, 91, 52, 97, 51, 14],
    [70, 11, 33, 28, 77, 73, 17, 78, 39, 68, 17, 57],
    [91, 71, 52, 38, 17, 14, 91, 43, 58, 50, 27, 29, 48],
    [63, 66,  4, 68, 89, 53, 67, 30, 73, 16, 69, 87, 40, 31],
    [ 4, 62, 98, 27, 23,  9, 70, 98, 73, 93, 38, 53, 60,  4, 23],
]

def max_path_brute(triangle, row, position):
    if row == len(triangle) - 1:
        return triangle[row][position]
    go_left  = max_path_brute(triangle, row + 1, position)
    go_right = max_path_brute(triangle, row + 1, position + 1)
    return triangle[row][position] + max(go_left, go_right)

result = max_path_brute(TRIANGLE, 0, 0)
print(f”Problem 18 maximum path sum: {result}”)
print(f”Paths explored: 2^14 = {2**14:,}”)
```

`best_from(row, position)` asks: what is the best total achievable from this cell to the bottom? If we're at the last row, the answer is just the cell's value. Otherwise, it's the cell's value plus whichever of the two paths below gives the better result.

This recursive approach explores every possible path. For 15 rows it finishes quickly. Run it — the answer is **1074**.

Since I know recursion can a coufsing topic to some here is a non-recursive  brute force solution:

```python
def maxPathSum(tri, m):
    # make a copy of the triangle first
    tri = [row[:] for row in tri]    
    for i in range(m-1, -1, -1):
        for j in range(i+1):
            if tri[i+1][j] > tri[i+1][j+1]:
                tri[i][j] += tri[i+1][j]
            else:
                tri[i][j] += tri[i+1][j+1]
    return tri[0][0]
```
---

## Stage 2: Modular Code — Load and Parse the Triangle

Before Stage 3 we need to handle both triangles with the same code. This means separating the data from the algorithm.

```python
# HELPER FUNCTIONS
def parse_triangle(text):
    triangle = []
    for line in text.strip().splitlines():
        row = []
        for value in line.split():
            row.append(int(value))
        triangle.append(row)
    return triangle

def load_triangle_from_file(filename):
    with open(filename) as file:
        return parse_triangle(file.read())

def max_path_brute(triangle):
    if row == len(triangle) - 1:
        return triangle[row][position]
    go_left  = max_path_brute(row + 1, position)
    go_right = max_path_brute(row + 1, position + 1)
    return triangle[row][position] + max(go_left, go_right)


# MAIN PROGRAM CODE
TRIANGLE_TEXT = """
75
95 64
17 47 82
18 35 87 10
20 4 82 47 65
19 1 23 75 3 34
88 2 77 73 7 63 67
99 65 4 28 6 16 70 92
41 41 26 56 83 40 80 70 33
41 48 72 33 47 32 37 16 94 29
53 71 44 65 25 43 91 52 97 51 14
70 11 33 28 77 73 17 78 39 68 17 57
91 71 52 38 17 14 91 43 58 50 27 29 48
63 66 4 68 89 53 67 30 73 16 69 87 40 31
4 62 98 27 23 9 70 98 73 93 38 53 60 4 23"""

triangle = parse_triangle(TRIANGLE_TEXT)
print(f"Problem 18: {max_path_brute(triangle, 0, 0)}")

# For Problem 67:
# triangle_67 = load_triangle_from_file('triangle.txt')
# print(f"Problem 67: {max_path_brute(triangle_67)}")
# WARNING: This will not finish in your lifetime for 100 rows.
```

The brute force function is clean and general. It works for Problem 18. It cannot work for Problem 67, and Stage 2's job is partly to make that clear — to show the correct algorithm waiting for a better engine.

---

## Stage 3: Dynamic Programming — Bottom Up

The brute force approach has the same problem we saw in Problem 15: **overlapping subproblems**. The best path from row 5, position 3 to the bottom gets computed once for every path that reaches (5, 3) from the top. For 15 rows that's manageable. For 100 rows it's catastrophic.

The dynamic programming insight: **work from the bottom up instead of the top down.**

Start at the second-to-last row. For each cell, ask: if I'm standing here, what's the best I can do from here to the bottom? The answer is simple — my value, plus whichever of the two cells directly below me is larger.

Then move up one row. Repeat. By the time we reach the top, the top cell contains the answer.

Here's the key: we only ever look one row ahead. We never re-examine lower rows. Each cell is visited exactly once.

Let's trace through the bottom of the example triangle:

```
Bottom row (row 14):   4  62  98  27  23   9  70  98  73  93  38  53  60   4  23

Row 13:  63  66   4  68  89  53  67  30  73  16  69  87  40  31
         For position 0: 63 + max(4, 62)   = 63 + 62  = 125
         For position 1: 66 + max(62, 98)  = 66 + 98  = 164
         For position 2:  4 + max(98, 27)  =  4 + 98  = 102
         ... and so on

After processing row 13, we replace it with these new totals.
Then work up to row 12, row 11, ... row 0.
```

```python
# HELPER FUNCTIONS
def parse_triangle(text):
    triangle = []
    for line in text.strip().splitlines():
        row = []
        for value in line.split():
            row.append(int(value))
        triangle.append(row)
    return triangle

def load_triangle_from_file(filename):
    with open(filename) as file:
        return parse_triangle(file.read())

def max_path_dp(triangle):
    # Start with a copy of the bottom row as our running best values
    best_totals = list(triangle[-1])

    # Work upward through each row above the bottom
    row_index = len(triangle) - 2
    while row_index >= 0:
        row = triangle[row_index]
        for position in range(len(row)):
            left_below  = best_totals[position]
            right_below = best_totals[position + 1]
            best_totals[position] = row[position] + max(left_below, right_below)
        row_index = row_index - 1

    return best_totals[0]


# MAIN PROGRAM CODE
TRIANGLE_TEXT = """75
95 64
17 47 82
18 35 87 10
20 4 82 47 65
19 1 23 75 3 34
88 2 77 73 7 63 67
99 65 4 28 6 16 70 92
41 41 26 56 83 40 80 70 33
41 48 72 33 47 32 37 16 94 29
53 71 44 65 25 43 91 52 97 51 14
70 11 33 28 77 73 17 78 39 68 17 57
91 71 52 38 17 14 91 43 58 50 27 29 48
63 66 4 68 89 53 67 30 73 16 69 87 40 31
4 62 98 27 23 9 70 98 73 93 38 53 60 4 23"""

triangle_18 = parse_triangle(TRIANGLE_TEXT)
print(f"Problem 18 (DP): {max_path_dp(triangle_18)}")

# Problem 67 — load from file, same function, no modification needed
# triangle_67 = load_triangle_from_file('triangle.txt')
# print(f"Problem 67 (DP): {max_path_dp(triangle_67)}")
```

The benchmark on 15-row triangle over 500 runs:

```
Brute force:  1,958 ms
DP:               9 ms
Speedup: ~226x  (on the SMALL triangle)
```

For Problem 67's 100-row triangle:

```
Brute force: 20 quadrillion years (estimated)
DP:          microseconds
```

**The same function solves both.** `max_path_dp` doesn't know whether the triangle has 15 rows or 100. It visits every cell exactly once regardless. The function that takes microseconds on Problem 18 takes microseconds on Problem 67.

> *This is what "general solution" means. The function solves a class of problems, not a specific instance. The algorithm that works on a 15-row triangle works on a 100-row triangle, a 1000-row triangle, or any size you give it. You write it once and it works.*

---

## The Real Lesson

**Stage 1** shows that brute force works for Problem 18 — 16,384 paths is manageable. It also makes clear why it fails for Problem 67: the path count doubles with every row added. This kind of growth — doubling each step — is called **exponential growth**, and it makes brute force completely impractical above a certain scale.

**Stage 2** separates parsing from solving. The code structure is ready for a better algorithm. It also makes the Problem 67 limitation explicit in a comment — not as a warning but as a setup for the payoff.

**Stage 3** introduces **dynamic programming** in its bottom-up form. The insight: work from the bottom up, combining known best values into new best values, visiting each cell exactly once. The result is an algorithm that scales witdef max_path_brute(triangle, row, position):
    if row == len(triangle) - 1:
        return triangle[row][position]
    go_left  = max_path_brute(triangle, row + 1, position)
    go_right = max_path_brute(triangle, row + 1, position + 1)
    return triangle[row][position] + max(go_left, go_right)

result = max_path_brute(TRIANGLE, 0, 0)
print(f”Problem 18 maximum path sum: {result}”)
print(f”Paths explored: 2^14 = {2**14:,}”)h the size of the input — O(n²) for an n-row triangle — rather than with the number of paths through it.

The contrast between 2^99 paths and 5,050 cell visits is the most dramatic performance comparison in this entire series. Both give the same answer. One takes 20 quadrillion years. One takes microseconds.

---

## Try It Yourself

**If you're just getting started:** Run Stage 3 on the Problem 18 triangle and verify the answer is 1074. Then trace through the bottom two rows manually — row 13 and row 14 — and verify that `max_path_dp` produces the correct running totals for each cell in row 13.

**Once that's comfortable:** Download `triangle.txt` from the Project Euler Problem 67 page and run `max_path_dp` on it. The answer should be 7273. Note how fast it runs — the 100-row triangle takes no longer than the 15-row one.

**If you want a real challenge:** The `max_path_dp` function modifies `best_totals` in place, reusing the same list across all rows. Can you trace through what `best_totals` contains after each row is processed? What does it contain after processing row 13? After row 12? After row 0?

---

## What's Next

Problem 22 is a data processing problem — working with a real file of over five thousand names. It introduces file input, sorting, and the idea of a data pipeline: a sequence of transformations that turns raw data into a final answer. It's also the problem where Stage 3 teaches something different from all the others: sometimes the standard library already has the best solution, and the real skill is knowing when to stop optimizing.

---

*All code in this series runs in standard Python — no installation beyond Python itself is required. If you need an IDE to get started, see the recommendations at the end of the Problem 001 article.*
