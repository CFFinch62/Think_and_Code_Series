# =============================================================================
# pe_series_library.py
#
# Reusable functions from the Project Euler Teaching Series
# "Problem Solving with Code"
#
# These are the functions that earned their place in a library — general
# enough to be useful beyond the specific problem that introduced them,
# clean enough to drop into any project without modification.
#
# CONTENTS
# ─────────────────────────────────────────────────────────────────────
#   1. NUMBER THEORY
#      is_prime(n)
#      prime_factors(n)
#      sieve_of_eratosthenes(limit)
#      primes_up_to(limit)
#
#   2. DIGITS & STRINGS
#      digits_from_string(text)
#      digit_list(n)
#      is_palindrome(value)
#
#   3. SEQUENCES
#      collatz_length(n)
#      collatz_length_memo(n)          — uses module-level cache
#
#   4. COMBINATORICS
#      count_lattice_paths(grid_size)
#      lattice_paths_formula(n)
#
#   5. SEARCH & OPTIMIZATION
#      max_window_product(digit_list, window_size)
#      coin_combinations_dp(target, coins)
#      min_path_right_down(matrix)
#      min_path_dijkstra(matrix)
#
#   6. DATA
#      parse_triangle(text)
#      parse_matrix(text)
#      load_text_file(filename)
#
# =============================================================================

import math
from heapq import heappush, heappop
from functools import lru_cache


# =============================================================================
# 1. NUMBER THEORY
# =============================================================================

def is_prime(n):
    """
    Return True if n is a prime number, False otherwise.

    Uses trial division up to sqrt(n). Handles edge cases for
    n < 2, n == 2, and even numbers before the main loop.

    Time complexity: O(sqrt(n))

    Usage:
        is_prime(7)   → True
        is_prime(12)  → False
        is_prime(2)   → True
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor = divisor + 2
    return True


def prime_factors(n):
    """
    Return a list of all prime factors of n, with repetition.

    Divides out each factor as it's found, so the remaining number
    shrinks with each step. If anything > 1 remains after trial
    division up to sqrt(n), it must itself be prime.

    Time complexity: O(sqrt(n))

    Usage:
        prime_factors(12)   → [2, 2, 3]
        prime_factors(13)   → [13]
        prime_factors(100)  → [2, 2, 5, 5]
    """
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n = n // divisor
        divisor = divisor + 1
    if n > 1:
        factors.append(n)
    return factors


def sieve_of_eratosthenes(limit):
    """
    Return a list of all prime numbers strictly less than limit.

    Uses the Sieve of Eratosthenes: mark all multiples of each
    prime as composite, starting at p-squared (smaller multiples
    were already marked by earlier primes).

    Time complexity: O(n log log n)
    Space complexity: O(n)

    Usage:
        sieve_of_eratosthenes(10)   → [2, 3, 5, 7]
        sieve_of_eratosthenes(20)   → [2, 3, 5, 7, 11, 13, 17, 19]
        len(sieve_of_eratosthenes(1_000_000))  → 78498
    """
    if limit <= 2:
        return []

    is_prime_flag = []
    for index in range(limit):
        is_prime_flag.append(True)
    is_prime_flag[0] = False
    is_prime_flag[1] = False

    candidate = 2
    while candidate * candidate < limit:
        if is_prime_flag[candidate] == True:
            multiple = candidate * candidate
            while multiple < limit:
                is_prime_flag[multiple] = False
                multiple = multiple + candidate
        candidate = candidate + 1

    prime_list = []
    for number in range(limit):
        if is_prime_flag[number] == True:
            prime_list.append(number)
    return prime_list


def primes_up_to(limit):
    """
    Return a list of all primes strictly less than limit.

    Wraps sieve_of_eratosthenes with a clear English name.
    Prefer this name in application code; reserve the full
    algorithm name for when the implementation matters.

    Usage:
        primes_up_to(50)  → [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    """
    return sieve_of_eratosthenes(limit)


# =============================================================================
# 2. DIGITS & STRINGS
# =============================================================================

def digits_from_string(text):
    """
    Convert a string of digit characters to a list of integers.

    Skips any non-digit characters (spaces, newlines, punctuation).
    Useful for parsing large numbers embedded in problem data.

    Usage:
        digits_from_string("1234")          → [1, 2, 3, 4]
        digits_from_string("73 16\n47 82")  → [7, 3, 1, 6, 4, 7, 8, 2]
    """
    digit_list = []
    for character in text:
        if character.isdigit():
            digit_list.append(int(character))
    return digit_list


def digit_list(n):
    """
    Return the digits of a positive integer as a list of integers.

    Usage:
        digit_list(1234)  → [1, 2, 3, 4]
        digit_list(7)     → [7]
        digit_list(100)   → [1, 0, 0]
    """
    return [int(character) for character in str(n)]


def is_palindrome(value):
    """
    Return True if the string representation of value reads
    the same forwards and backwards.

    Works for integers, strings, and anything with a str() form.

    Usage:
        is_palindrome(9009)    → True
        is_palindrome(1234)    → False
        is_palindrome("racecar") → True
    """
    text = str(value)
    return text == text[::-1]


# =============================================================================
# 3. SEQUENCES
# =============================================================================

def collatz_length(n):
    """
    Return the number of steps in the Collatz sequence starting from n,
    including both the starting value and the final 1.

    Rule: if n is even, next = n // 2. If n is odd, next = 3n + 1.
    Repeat until reaching 1.

    Usage:
        collatz_length(1)   → 1
        collatz_length(13)  → 10
        collatz_length(27)  → 112
    """
    count = 1
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = (3 * n) + 1
        count = count + 1
    return count


# Module-level cache for memoized Collatz lengths.
# Persists across all calls to collatz_length_memo in the same program.
_collatz_cache = {1: 1}

def collatz_length_memo(n):
    """
    Return the Collatz chain length from n, using memoization.

    Follows the chain until hitting a cached value, then fills in
    all intermediate values on the way back. Dramatically faster
    than collatz_length() when called for many starting values.

    Shares a module-level cache (_collatz_cache) across all calls.

    Usage:
        collatz_length_memo(13)  → 10
        collatz_length_memo(27)  → 112
        # Second call is instant — result already in cache
        collatz_length_memo(13)  → 10
    """
    path = []
    current = n
    while current not in _collatz_cache:
        path.append(current)
        if current % 2 == 0:
            current = current // 2
        else:
            current = (3 * current) + 1
    known_length = _collatz_cache[current]
    for value in reversed(path):
        known_length = known_length + 1
        _collatz_cache[value] = known_length
    return _collatz_cache[n]


# =============================================================================
# 4. COMBINATORICS
# =============================================================================

def count_lattice_paths(grid_size):
    """
    Return the number of routes through a grid_size × grid_size grid,
    moving only right or down from top-left to bottom-right.

    Equivalent to C(2*grid_size, grid_size) — the combinatorial formula.
    Uses math.comb for a direct O(1) calculation.

    Usage:
        count_lattice_paths(2)   → 6
        count_lattice_paths(10)  → 184756
        count_lattice_paths(20)  → 137846528640
    """
    return math.comb(2 * grid_size, grid_size)


def choose(n, k):
    """
    Return the binomial coefficient C(n, k) — "n choose k."

    The number of ways to choose k items from a set of n,
    where order does not matter.

    C(n, k) = n! / (k! * (n-k)!)

    Usage:
        choose(5, 2)   → 10
        choose(40, 20) → 137846528640
        choose(10, 0)  → 1
    """
    return math.comb(n, k)


# =============================================================================
# 5. SEARCH & OPTIMIZATION
# =============================================================================

def max_window_product(digit_list, window_size):
    """
    Return the maximum product of any window_size consecutive elements
    in digit_list.

    Uses a zero-aware sliding window: skips full recomputation when
    no zeros are present in the window, recomputes from scratch when
    recovering from a zero window.

    Time complexity: O(n)

    Usage:
        max_window_product([7,3,1,6,7,1,7,6,5,3,1,3,3,0,6], 4)  → 756
    """
    total = len(digit_list)
    if total < window_size:
        return 0

    zero_count = 0
    current_product = 1
    for digit in digit_list[:window_size]:
        if digit == 0:
            zero_count = zero_count + 1
        else:
            current_product = current_product * digit
    if zero_count > 0:
        current_product = 0
    best = current_product

    for position in range(1, total - window_size + 1):
        outgoing = digit_list[position - 1]
        incoming = digit_list[position + window_size - 1]
        if outgoing == 0:
            zero_count = zero_count - 1
        if incoming == 0:
            zero_count = zero_count + 1
        if zero_count > 0:
            current_product = 0
        elif outgoing == 0:
            current_product = 1
            for digit in digit_list[position : position + window_size]:
                current_product = current_product * digit
        else:
            current_product = (current_product // outgoing) * incoming
        if current_product > best:
            best = current_product

    return best


def coin_combinations_dp(target, coins):
    """
    Return the number of ways to make target using the given coin
    denominations, where each denomination may be used any number of times.

    Uses bottom-up dynamic programming (tabulation).
    Order of coins does not matter — combinations only, not permutations.

    Time complexity: O(target * len(coins))
    Space complexity: O(target)

    Usage:
        coin_combinations_dp(200, [1,2,5,10,20,50,100,200])  → 73682
        coin_combinations_dp(10, [1,2,5])                     → 10
    """
    ways = []
    for amount in range(target + 1):
        ways.append(0)
    ways[0] = 1
    for coin in sorted(coins):
        for amount in range(coin, target + 1):
            ways[amount] = ways[amount] + ways[amount - coin]
    return ways[target]


def min_path_right_down(matrix):
    """
    Return the minimum path sum from top-left to bottom-right of matrix,
    moving only right or down.

    Uses bottom-up dynamic programming. Each cell's minimum cost is
    its value plus the minimum of the cost from above and from the left.

    Time complexity: O(rows * cols)
    Space complexity: O(rows * cols)

    Usage:
        matrix = [[1,3,1],[1,5,1],[4,2,1]]
        min_path_right_down(matrix)  → 7
    """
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
    """
    Return the minimum path sum from top-left to bottom-right of matrix,
    moving in any of the four cardinal directions (up, down, left, right).

    Uses Dijkstra's algorithm with a min-heap priority queue.
    Each cell is a graph node; moving to an adjacent cell costs that
    cell's value. Returns the minimum total cost path.

    Time complexity: O(n^2 * log n) for an n×n matrix
    Space complexity: O(n^2)

    Usage:
        matrix = [[1,3,1],[1,5,1],[4,2,1]]
        min_path_dijkstra(matrix)  → 7
    """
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


def max_path_dp(triangle):
    """
    Return the maximum sum path from apex to base of a triangle,
    where each step moves to an adjacent element in the next row.

    Triangle is a list of lists. Uses bottom-up dynamic programming,
    processing from the bottom row upward.

    Time complexity: O(n^2) for an n-row triangle
    Space complexity: O(n)

    Usage:
        triangle = [[3],[7,4],[2,4,6],[8,5,9,3]]
        max_path_dp(triangle)  → 23
    """
    best = list(triangle[-1])
    row_index = len(triangle) - 2
    while row_index >= 0:
        row = triangle[row_index]
        for position in range(len(row)):
            best[position] = row[position] + max(best[position], best[position + 1])
        row_index = row_index - 1
    return best[0]


# =============================================================================
# 6. DATA LOADING & PARSING
# =============================================================================

def parse_triangle(text):
    """
    Parse a whitespace-delimited triangle into a list of lists of integers.

    Each line of text becomes one row of the triangle. Values are
    separated by spaces.

    Usage:
        text = "3\\n7 4\\n2 4 6"
        parse_triangle(text)  → [[3], [7, 4], [2, 4, 6]]
    """
    triangle = []
    for line in text.strip().splitlines():
        row = []
        for value in line.split():
            row.append(int(value))
        triangle.append(row)
    return triangle


def parse_matrix(text):
    """
    Parse a comma-delimited matrix into a list of lists of integers.

    Each line of text becomes one row. Values are separated by commas.

    Usage:
        text = "1,2,3\\n4,5,6"
        parse_matrix(text)  → [[1,2,3],[4,5,6]]
    """
    matrix = []
    for line in text.strip().splitlines():
        row = []
        for value in line.split(','):
            row.append(int(value))
        matrix.append(row)
    return matrix


def parse_names(text):
    """
    Parse a Project Euler names file into a sorted list of name strings.

    Input format: "NAME1","NAME2","NAME3",...
    Returns names stripped of quotes, in alphabetical order.

    Usage:
        text = '"MARY","ALICE","BOB"'
        parse_names(text)  → ['ALICE', 'BOB', 'MARY']
    """
    raw_parts = text.split(',')
    name_list = []
    for part in raw_parts:
        name_list.append(part.strip('"'))
    return sorted(name_list)


def load_text_file(filename):
    """
    Read the entire contents of a text file and return as a string.

    Usage:
        text = load_text_file('names.txt')
        names = parse_names(text)
    """
    with open(filename) as file:
        return file.read()


# =============================================================================
# QUICK SELF-TEST
# Run this file directly to verify all functions produce expected results.
# =============================================================================

if __name__ == '__main__':
    print("Running library self-test...\n")

    # Number theory
    assert is_prime(2)  == True,  "is_prime(2)"
    assert is_prime(7)  == True,  "is_prime(7)"
    assert is_prime(9)  == False, "is_prime(9)"
    assert is_prime(1)  == False, "is_prime(1)"
    print("  is_prime              ✓")

    assert prime_factors(12)  == [2, 2, 3],  "prime_factors(12)"
    assert prime_factors(13)  == [13],        "prime_factors(13)"
    assert prime_factors(100) == [2, 2, 5, 5], "prime_factors(100)"
    print("  prime_factors         ✓")

    assert sieve_of_eratosthenes(10) == [2, 3, 5, 7], "sieve(10)"
    assert len(sieve_of_eratosthenes(100)) == 25,     "sieve(100) count"
    print("  sieve_of_eratosthenes ✓")

    # Digits & strings
    assert digits_from_string("1234") == [1, 2, 3, 4], "digits_from_string"
    assert is_palindrome(9009)  == True,  "is_palindrome(9009)"
    assert is_palindrome(1234)  == False, "is_palindrome(1234)"
    print("  digits & strings      ✓")

    # Sequences
    assert collatz_length(13) == 10,  "collatz_length(13)"
    assert collatz_length(1)  == 1,   "collatz_length(1)"
    assert collatz_length_memo(13) == 10, "collatz_length_memo(13)"
    assert collatz_length_memo(27) == 112, "collatz_length_memo(27)"
    print("  sequences             ✓")

    # Combinatorics
    assert count_lattice_paths(2)  == 6,           "lattice_paths(2)"
    assert count_lattice_paths(20) == 137846528820, "lattice_paths(20)"
    assert choose(5, 2) == 10, "choose(5,2)"
    print("  combinatorics         ✓")

    # Search & optimization
    test_digits = [7, 3, 1, 6, 7, 1, 7, 6, 5, 3, 1, 3, 3, 0, 6]
    assert max_window_product(test_digits, 4) == 630, "max_window_product"
    print("  max_window_product    ✓")

    assert coin_combinations_dp(200, [1,2,5,10,20,50,100,200]) == 73682, "coin_combinations_dp"
    assert coin_combinations_dp(10, [1,2,5]) == 10, "coin_combinations_dp(10)"
    print("  coin_combinations_dp  ✓")

    sample_matrix = [
        [131, 673, 234, 103,  18],
        [201,  96, 342, 965, 150],
        [630, 803, 746, 422, 111],
        [537, 699, 497, 121, 956],
        [805, 732, 524,  37, 331],
    ]
    assert min_path_right_down(sample_matrix) == 2427, "min_path_right_down"
    assert min_path_dijkstra(sample_matrix)   == 2297, "min_path_dijkstra"
    print("  matrix path functions ✓")

    sample_triangle = [[3],[7,4],[2,4,6],[8,5,9,3]]
    assert max_path_dp(sample_triangle) == 23, "max_path_dp"
    print("  max_path_dp           ✓")

    # Data parsing
    assert parse_triangle("3\n7 4\n2 4 6") == [[3],[7,4],[2,4,6]], "parse_triangle"
    assert parse_matrix("1,2\n3,4") == [[1,2],[3,4]], "parse_matrix"
    assert parse_names('"MARY","ALICE"') == ['ALICE', 'MARY'], "parse_names"
    print("  data parsing          ✓")

    print("\nAll tests passed.")
