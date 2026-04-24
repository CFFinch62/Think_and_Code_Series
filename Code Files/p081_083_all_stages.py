# =============================================================================
# PROJECT EULER - PROBLEMS 81 / 82 / 83
# This file focuses on Problem 83 (the hardest of the trilogy) but
# documents the progression from P81 to P83 as a design escalation lesson.
#
# P81: Move only RIGHT and DOWN through an 80×80 matrix. Minimize path sum.
# P82: Move RIGHT, UP, or DOWN. Start at any left-column cell, end right column.
# P83: Move in ANY of 4 directions. Find minimum sum path, top-left to bottom-right.
#
# LESSON OF THE TRILOGY:
# P81 is solvable with simple DP (like the triangle problems).
# P82 breaks simple DP — you need row-by-row relaxation.
# P83 breaks that too — you need a proper shortest-path algorithm.
# Each problem seems minor change but requires a fundamentally different tool.
# This is how real engineering works: requirements shift, abstractions break,
# and you need to recognize when to change tools.
#
# STAGE 1: Single file — Problem 81 (right/down only) using simple DP.
# ─────────────────────────────────────────────────────────────────────────────
# LESSON: The constraint "only right and down" makes this a simple DP.
#         Each cell's minimum cost = its value + min(cost from above, cost from left).
#         No search required — the dependency order is fixed.
# =============================================================================

# Inline 5×5 sample matrix (P83 from Project Euler problem statement)
SAMPLE = [
    [131, 673, 234, 103,  18],
    [201,  96, 342, 965, 150],
    [630, 803, 746, 422, 111],
    [537, 699, 497, 121, 956],
    [805, 732, 524,  37, 331],
]

def min_path_right_down(matrix):
    """P81: Minimum sum path, moving only right or down. O(n²) DP."""
    rows, cols = len(matrix), len(matrix[0])
    dp = [[float('inf')] * cols for _ in range(rows)]
    dp[0][0] = matrix[0][0]

    for r in range(rows):
        for c in range(cols):
            val = matrix[r][c]
            if r > 0:
                dp[r][c] = min(dp[r][c], dp[r-1][c] + val)
            if c > 0:
                dp[r][c] = min(dp[r][c], dp[r][c-1] + val)
            if r == 0 and c == 0:
                dp[r][c] = val

    return dp[-1][-1]

print(f"P81 min path (right/down only) in sample: {min_path_right_down(SAMPLE)}")
print(f"  Expected: 2427")


# =============================================================================
# STAGE 2: Modular — Problem 83 (4-direction) naive/complete search.
# ─────────────────────────────────────────────────────────────────────────────
# LESSON: When movement can go in any direction, simple DP breaks.
#         Cycles are possible. You can't process cells in a fixed order.
#         You need to SEARCH — try all paths and find the minimum.
#         BFS with weights → Dijkstra's algorithm.
# =============================================================================

from heapq import heappush, heappop
import math

def parse_matrix(text):
    """Parse a matrix from comma-separated rows."""
    return [[int(x) for x in row.split(',')]
            for row in text.strip().splitlines()]

def min_path_four_directions(matrix):
    """
    P83: Minimum sum path from top-left to bottom-right, 4 directions.
    Uses Dijkstra's algorithm — the canonical shortest-path solution
    for weighted graphs with non-negative edge weights.
    """
    rows, cols = len(matrix), len(matrix[0])
    DIRECTIONS = [(0, 1), (0, -1), (1, 0), (-1, 0)]   # right, left, down, up

    dist = [[float('inf')] * cols for _ in range(rows)]
    dist[0][0] = matrix[0][0]

    # Min-heap: (cost_so_far, row, col)
    heap = [(matrix[0][0], 0, 0)]

    while heap:
        cost, r, c = heappop(heap)

        if cost > dist[r][c]:
            continue   # Stale entry — we already found a better path here

        if r == rows - 1 and c == cols - 1:
            return cost   # Reached the destination

        for dr, dc in DIRECTIONS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                new_cost = cost + matrix[nr][nc]
                if new_cost < dist[nr][nc]:
                    dist[nr][nc] = new_cost
                    heappush(heap, (new_cost, nr, nc))

    return dist[-1][-1]


result = min_path_four_directions(SAMPLE)
print(f"\nStage 2 — P83 min path (4-direction) in sample: {result}")
print(f"  Expected: 2297")


# =============================================================================
# STAGE 3: Optimized — Dijkstra with full 80×80 matrix + file loading.
# ─────────────────────────────────────────────────────────────────────────────
# LESSON: Dijkstra's algorithm IS the Stage 3 optimization for P83.
#         There is no "make it faster" beyond what Dijkstra already gives you.
#         This is Stage 4 territory for most problems — but here, the "external
#         algorithm" (Dijkstra) is simple enough to implement natively.
#
#   THE DIJKSTRA INSIGHT:
#   - Treat the matrix as a weighted directed graph.
#   - Each cell is a node. Moving to an adjacent cell costs that cell's value.
#   - "Minimum path sum" = "shortest path in weighted graph."
#   - A priority queue always processes the lowest-cost frontier node next.
#   - Once a node is popped from the heap, its shortest path is FINAL.
#
#   WHY THIS MATTERS BEYOND PROJECT EULER:
#   - GPS navigation is Dijkstra on a road graph
#   - Network routing uses Dijkstra/Bellman-Ford variants
#   - Game AI pathfinding uses A* (Dijkstra + heuristic)
#   - Protein folding, circuit layout, compiler register allocation
#
#   You didn't "just solve a puzzle." You implemented a foundational
#   algorithm that powers systems you use every day.
# =============================================================================

import time
import heapq

def min_path_dijkstra(matrix):
    """
    Full Dijkstra implementation for 4-direction matrix path minimization.
    Time: O(n² log n) for an n×n matrix.
    Space: O(n²)
    """
    rows, cols = len(matrix), len(matrix[0])
    DIRS = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    dist = [[math.inf] * cols for _ in range(rows)]
    dist[0][0] = matrix[0][0]
    heap = [(matrix[0][0], 0, 0)]

    while heap:
        cost, r, c = heapq.heappop(heap)
        if cost > dist[r][c]:
            continue
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                nc_cost = cost + matrix[nr][nc]
                if nc_cost < dist[nr][nc]:
                    dist[nr][nc] = nc_cost
                    heapq.heappush(heap, (nc_cost, nr, nc))

    return dist[rows-1][cols-1]


# ── Full verification ─────────────────────────────────────────────────────────
print(f"\nStage 3 — Verification on 5×5 sample:")
print(f"  P81 (right/down DP):     {min_path_right_down(SAMPLE)}  (expected 2427)")
print(f"  P83 (4-direction Dijkstra): {min_path_dijkstra(SAMPLE)}  (expected 2297)")

# ── Load from file (for the real 80×80 problem) ───────────────────────────────
print()
print("─" * 60)
print("To solve with the real 80×80 matrix (p083_matrix.txt):")
print("  with open('p083_matrix.txt') as f:")
print("      matrix = parse_matrix(f.read())")
print("  print(min_path_dijkstra(matrix))")
print("─" * 60)
print()
print("  THE TRILOGY LESSON IN ONE PARAGRAPH:")
print("  P81 has a fixed traversal order → simple DP.")
print("  P82 breaks ordering in one dimension → iterative relaxation.")
print("  P83 breaks ordering entirely → Dijkstra (weighted graph search).")
print("  The underlying algorithm didn't change; the CONSTRAINTS did.")
print("  Each relaxation of a constraint required a more general tool.")
print("  This is the actual engineering design process: prototype with")
print("  the simplest model, discover its assumptions, generalize.")
