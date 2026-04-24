# When the Rules Change, So Does the Tool

*Problem Solving with Code | Project Euler Problems 081 & 083*

---

This is the final article in the series, and it pairs two problems deliberately — just like Problems 18 and 67.

**Problem 81** reads:

> *Find the minimal path sum, in matrix.txt, an 80×80 matrix, from the top left to the bottom right by only moving right and down.*

**Problem 83** reads:

> *Find the minimal path sum in matrix.txt from the top left to the bottom right by moving left, right, up, and down.*

The matrix is the same. The start and end points are the same. The goal — find the path that minimizes the sum of values along the way — is the same.

One constraint changes: which directions you're allowed to move.

That single change requires three different algorithms across the three problems in this set (81, 82, and 83). We'll focus on 81 and 83 — the first and last of the trilogy — because together they tell the complete story.

---

## The Matrix

The full problem uses an 80×80 matrix loaded from a file. We'll use the 5×5 sample from the problem statement for all explanations:

```
131  673  234  103   18
201   96  342  965  150
630  803  746  422  111
537  699  497  121  956
805  732  524   37  331
```

For Problem 81 (right and down only), the minimum path sum through this 5×5 is **2427**.
For Problem 83 (all four directions), it's **2297** — a lower sum is possible when you can move freely.

---

## Problem 81: Right and Down Only — DP Again

This looks a lot like Problems 18 and 67. In both of those, we moved through a triangle going left or right. Here we move through a grid going right or down. The same bottom-up DP idea applies.

For each cell, the minimum cost to reach it is: the cell's own value, plus the minimum of the cost to reach the cell above it and the cost to reach the cell to its left. Cells in the top row can only be reached from the left. Cells in the left column can only be reached from above. The top-left cell is the starting point — its cost is just its own value.

Process cells left-to-right, top-to-bottom. Each cell only needs the cells already processed. No search required.

```python
SAMPLE = [
    [131, 673, 234, 103,  18],
    [201,  96, 342, 965, 150],
    [630, 803, 746, 422, 111],
    [537, 699, 497, 121, 956],
    [805, 732, 524,  37, 331],
]

def min_path_right_down(matrix):
    number_of_rows = len(matrix)
    number_of_cols = len(matrix[0])

    # Build a cost table — same size as the matrix
    # Start with very large numbers so any real cost will replace them
    cost = []
    for row in range(number_of_rows):
        cost.append([float('inf')] * number_of_cols)

    cost[0][0] = matrix[0][0]

    for row in range(number_of_rows):
        for col in range(number_of_cols):
            if row == 0 and col == 0:
                continue  # Starting cell already set
            cell_value = matrix[row][col]
            cost_from_above = cost[row - 1][col] if row > 0 else float('inf')
            cost_from_left  = cost[row][col - 1] if col > 0 else float('inf')
            cost[row][col] = cell_value + min(cost_from_above, cost_from_left)

    return cost[number_of_rows - 1][number_of_cols - 1]


print(f"P81 minimum path (right/down): {min_path_right_down(SAMPLE)}")
print(f"Expected: 2427")
```

Same idea as the triangle problems: visit each cell once, in a fixed order, using previously computed costs. O(n²) time, O(n²) space.

---

## Why Problem 81's Approach Breaks for Problem 83

In Problem 81, movement is constrained: only right and down. This gives a fixed **dependency order** — any cell's cost depends only on cells above it and to its left, which have already been computed when we process it. We can sweep left-to-right, top-to-bottom, and every dependency is satisfied when we need it.

In Problem 83, you can move in any of four directions. This breaks the fixed dependency order completely. The minimum cost to reach cell (3, 2) might come from the right — from cell (3, 3), which we haven't processed yet. Or from below. Or from a path that zigzags through multiple cells.

There's no sweep order that guarantees all dependencies are satisfied when each cell is processed. We need an algorithm that can handle arbitrary dependency relationships and still find the globally optimal answer.

That algorithm is **Dijkstra's**.

---

## A Graph in Disguise

Dijkstra's algorithm solves shortest-path problems on **weighted graphs** — networks of nodes connected by edges, where each edge has a cost. It finds the lowest-cost path from a starting node to a destination.

Our matrix *is* a weighted graph. Each cell is a node. Moving to an adjacent cell is an edge, and the cost of that edge is the value of the cell you're moving into. "Minimum path sum" and "shortest path in a weighted graph" are the same problem.

Dijkstra's works by maintaining a priority queue — a list of cells sorted by their current known cost from the start. At each step:

1. Pop the cell with the lowest known cost.
2. For each neighbor of that cell, compute the cost of reaching that neighbor through the current cell.
3. If that cost is better than the neighbor's current known cost, update it and add the neighbor to the queue.
4. Repeat until the destination is popped from the queue.

The key property: **when a cell is popped from the queue, its cost is final**. No future path can improve on it, because the queue is sorted by cost and all edge weights are non-negative. This is what makes the algorithm correct.

---

## Stage 2: Make It Work — Dijkstra for Problem 83

```python
# LIBRARY IMPORTS
from heapq import heappush, heappop

# HELPER FUNCTIONS
def parse_matrix(text):
    matrix = []
    for line in text.strip().splitlines():
        row = []
        for value in line.split(','):
            row.append(int(value))
        matrix.append(row)
    return matrix

def load_matrix_from_file(filename):
    with open(filename) as file:
        return parse_matrix(file.read())

def min_path_four_directions(matrix):
    number_of_rows = len(matrix)
    number_of_cols = len(matrix[0])
    DIRECTIONS = [(0, 1), (0, -1), (1, 0), (-1, 0)]  # right, left, down, up

    # Known minimum cost to reach each cell — start with infinity everywhere
    min_cost = []
    for row in range(number_of_rows):
        min_cost.append([float('inf')] * number_of_cols)
    min_cost[0][0] = matrix[0][0]

    # Priority queue: (cost_so_far, row, col)
    queue = [(matrix[0][0], 0, 0)]

    while len(queue) > 0:
        current_cost, row, col = heappop(queue)

        # If we've already found a better path to this cell, skip it
        if current_cost > min_cost[row][col]:
            continue

        # If we reached the destination, we're done
        if row == number_of_rows - 1 and col == number_of_cols - 1:
            return current_cost

        # Try moving in each direction
        for row_delta, col_delta in DIRECTIONS:
            next_row = row + row_delta
            next_col = col + col_delta

            # Stay within the matrix
            if next_row < 0 or next_row >= number_of_rows:
                continue
            if next_col < 0 or next_col >= number_of_cols:
                continue

            new_cost = current_cost + matrix[next_row][next_col]

            if new_cost < min_cost[next_row][next_col]:
                min_cost[next_row][next_col] = new_cost
                heappush(queue, (new_cost, next_row, next_col))

    return min_cost[number_of_rows - 1][number_of_cols - 1]


# MAIN PROGRAM CODE
SAMPLE = [
    [131, 673, 234, 103,  18],
    [201,  96, 342, 965, 150],
    [630, 803, 746, 422, 111],
    [537, 699, 497, 121, 956],
    [805, 732, 524,  37, 331],
]

print(f"P83 minimum path (4 directions): {min_path_four_directions(SAMPLE)}")
print(f"Expected: 2297")
```

> NOTE: *`heappush` and `heappop` from Python's `heapq` module implement a **min-heap** — a data structure that always gives you the smallest item when you pop from it. The smallest item is determined by the first element of each tuple, which is the cost. So `heappop(queue)` always gives us the unprocessed cell with the lowest known cost so far — exactly what Dijkstra's algorithm needs.*
>
> *The expanded equivalent of maintaining a sorted-by-minimum queue without `heapq` would require searching the entire list for the minimum at each step — O(n) per pop instead of O(log n). For an 80×80 matrix (6,400 cells) this difference matters.*

---

## Stage 3: The Full Solution — Both Problems, One File

```python
# LIBRARY IMPORTS
from heapq import heappush, heappop
import math

# HELPER FUNCTIONS
def parse_matrix(text):
    matrix = []
    for line in text.strip().splitlines():
        row = []
        for value in line.split(','):
            row.append(int(value))
        matrix.append(row)
    return matrix

def load_matrix_from_file(filename):
    with open(filename) as file:
        return parse_matrix(file.read())

def min_path_right_down(matrix):
    number_of_rows = len(matrix)
    number_of_cols = len(matrix[0])
    cost = []
    for row in range(number_of_rows):
        cost.append([math.inf] * number_of_cols)
    cost[0][0] = matrix[0][0]
    for row in range(number_of_rows):
        for col in range(number_of_cols):
            if row == 0 and col == 0:
                continue
            cell_value = matrix[row][col]
            from_above = cost[row - 1][col] if row > 0 else math.inf
            from_left  = cost[row][col - 1] if col > 0 else math.inf
            cost[row][col] = cell_value + min(from_above, from_left)
    return cost[number_of_rows - 1][number_of_cols - 1]

def min_path_dijkstra(matrix):
    number_of_rows = len(matrix)
    number_of_cols = len(matrix[0])
    DIRECTIONS = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    dist = []
    for row in range(number_of_rows):
        dist.append([math.inf] * number_of_cols)
    dist[0][0] = matrix[0][0]
    queue = [(matrix[0][0], 0, 0)]
    while len(queue) > 0:
        cost, row, col = heappop(queue)
        if cost > dist[row][col]:
            continue
        for row_delta, col_delta in DIRECTIONS:
            next_row = row + row_delta
            next_col = col + col_delta
            if 0 <= next_row < number_of_rows and 0 <= next_col < number_of_cols:
                new_cost = cost + matrix[next_row][next_col]
                if new_cost < dist[next_row][next_col]:
                    dist[next_row][next_col] = new_cost
                    heappush(queue, (new_cost, next_row, next_col))
    return dist[number_of_rows - 1][number_of_cols - 1]


# MAIN PROGRAM CODE
SAMPLE = [
    [131, 673, 234, 103,  18],
    [201,  96, 342, 965, 150],
    [630, 803, 746, 422, 111],
    [537, 699, 497, 121, 956],
    [805, 732, 524,  37, 331],
]

print(f"Sample — P81 (right/down):       {min_path_right_down(SAMPLE)}  (expected 2427)")
print(f"Sample — P83 (all directions):   {min_path_dijkstra(SAMPLE)}  (expected 2297)")

# With the real 80x80 matrix:
# matrix = load_matrix_from_file('matrix.txt')
# print(f"P81 answer: {min_path_right_down(matrix)}")
# print(f"P83 answer: {min_path_dijkstra(matrix)}")
```

---

## Why This Matters Beyond Project Euler

Dijkstra's algorithm is not a Project Euler curiosity. It's infrastructure.

Every time you use GPS navigation, Dijkstra's algorithm (or a close relative) is finding the shortest path through a road network. Every time a network packet travels from your computer to a server across the internet, routing protocols built on Dijkstra's logic determine the path. Game engines use A* — Dijkstra's with a heuristic — for character pathfinding. Compiler tools use it for register allocation.

The pattern is always the same: a weighted graph, a starting node, a destination, and the question "what is the cheapest way to get there?" The insight Dijkstra had — process nodes in order of their current known cost, and mark each cost as final when it's popped — produces a correct, efficient answer to that question in every domain where it appears.

> *You didn't just solve a puzzle. You implemented a foundational algorithm that powers systems you use every day. That's a reasonable thing to feel good about.*

---

## The Trilogy's Full Lesson

The three problems — 81, 82, 83 — escalate by relaxing movement constraints one step at a time.

**P81: Right and down only.** Fixed traversal order → simple DP. Each cell depends only on cells already processed.

**P82: Right, up, or down.** The fixed order breaks in one dimension. You need iterative relaxation — repeatedly updating costs until they stabilize.

**P83: All four directions.** The fixed order breaks entirely. Cycles are possible. You need Dijkstra — a priority queue that always processes the globally cheapest unvisited node next.

Each step looks like a minor change. Each step requires a fundamentally different tool.

This is how real software development works. A requirement changes. The assumption that justified your current design is no longer valid. You have to recognize which assumption broke, understand what class of problem you're now solving, and choose the appropriate tool.

The algorithm didn't change. The constraints did. The skill is knowing which algorithm fits which constraints.

---

## Try It Yourself

**If you're just getting started:** Run both `min_path_right_down` and `min_path_dijkstra` on the 5×5 sample. Verify the answers 2427 and 2297. Can you trace a path through the sample that sums to 2297? (It requires moving left or up at least once.)

**Once that's comfortable:** Download `matrix.txt` from the Project Euler Problem 81 page (it works for both 81 and 83). Run both functions on the full 80×80 matrix. The answers are 427337 for P81 and 425185 for P83.

**If you want a real challenge:** Problem 82 sits between 81 and 83 — you can move right, up, or down, and you can start from any cell in the left column and end at any cell in the right column. It breaks the simple DP from P81 but doesn't quite need the full Dijkstra from P83. Can you figure out what it needs? (Hint: think about which assumption from P81 breaks first.)

**NOTE:** There are other algorithms for getting this type of problem solved. Dijkstra's algorithm is considered fundamental in teaching this kind of problem. Do some research and see what else might get the job done and even in less code, but perhaps harder to decipher at first glance, such as: **Bellman-Ford** (with early exit), **A***, **BFS ( Breadth First Search)**, **Floyd-Warshall**, and **Johnson's**.

---

*All code in this series runs in standard Python — no installation beyond Python itself is required. If you need an IDE to get started, see the recommendations at the end of the Problem 001 article.*
