# Never Compute the Same Thing Twice

*Problem Solving with Code | Project Euler Problem 014*

---

The fourteenth Project Euler problem reads like this:

> *The following iterative sequence is defined for the set of positive integers:*
> *n → n/2 (n is even)*
> *n → 3n + 1 (n is odd)*
> *Using the rule above and starting with 13, we generate the following sequence: 13 → 40 → 20 → 10 → 5 → 16 → 8 → 4 → 2 → 1*
> *Which starting number, under one million, produces the longest chain?*

Two rules. Incredibly simple. And yet the chains they produce are so unpredictable that mathematicians have been studying this sequence for decades without fully understanding it.

This problem introduces **memoization** — one of the most powerful and broadly applicable optimization techniques in all of programming. Once you understand it here, you'll recognize opportunities to use it for the rest of your programming life.

---

## The Collatz Sequence

The rule is this: if a number is even, divide it by 2. If it's odd, multiply by 3 and add 1. Repeat until you reach 1.

Starting from 13:
```
13 → 40 → 20 → 10 → 5 → 16 → 8 → 4 → 2 → 1
```
That's 10 steps.

Starting from 27:
```
27 → 82 → 41 → 124 → 62 → 31 → 94 → 47 → 142 → 71 → 214 → 107 → 322 → 161 → 484 → 242 → 121 → 364 → 182 → 91 → 274 → 137 → 412 → 206 → 103 → 310 → 155 → 466 → 233 → 700 → 350 → 175 → 526 → 263 → 790 → 395 → 1186 → 593 → 1780 → 890 → 445 → 1336 → 668 → 334 → 167 → 502 → 251 → 754 → 377 → 1132 → 566 → 283 → 850 → 425 → 1276 → 638 → 319 → 958 → 479 → 1438 → 719 → 2158 → 1079 → 3238 → 1619 → 4858 → 2429 → 7288 → 3644 → 1822 → 911 → 2734 → 1367 → 4102 → 2051 → 6154 → 3077 → 9232 → 4616 → 2308 → 1154 → 577 → 1732 → 866 → 433 → 1300 → 650 → 325 → 976 → 488 → 244 → 122 → 61 → 184 → 92 → 46 → 23 → 70 → 35 → 106 → 53 → 160 → 80 → 40 → 20 → 10 → 5 → 16 → 8 → 4 → 2 → 1
```
That's 112 steps — and the sequence climbs as high as 9,232 before eventually falling back to 1.

Nobody has ever proven that every starting number eventually reaches 1. It is widely believed to be true — it's been verified for all numbers up to an extraordinarily large limit — but a mathematical proof remains elusive. This open question is called the **Collatz conjecture**. We're going to assume it's true and just find the longest chain below one million.

---

## Before We Write Any Code: Spot the Overlap

Before writing anything, look carefully at the two sequences above.

The sequence starting from 13 passes through: 13, 40, 20, 10, 5, 16, 8, 4, 2, 1.
The sequence starting from 27 eventually reaches 40, then continues: 40, 20, 10, 5, 16, 8, 4, 2, 1.

Both sequences pass through 40 and follow exactly the same path to 1 from there. If we've already computed how many steps it takes to get from 40 to 1, we don't need to compute it again when processing 27 — we can just look it up.

This observation — that many starting numbers share overlapping chains — is the key to making this problem fast. But let's build the naive version first.

---

## Stage 1: Make It Work

```python
def collatz_length(starting_number):
    count = 1
    number = starting_number
    while number != 1:
        if number % 2 == 0:
            number = number // 2
        else:
            number = (3 * number) + 1
        count = count + 1
    return count


best_start = 1
best_length = 1

for start in range(1, 1_000_000):
    length = collatz_length(start)
    if length > best_length:
        best_length = length
        best_start = start

print(f"Starting number with longest chain: {best_start}")
print(f"Chain length: {best_length}")
```

`collatz_length` follows the rules until reaching 1, counting steps as it goes. The main loop tries every starting number from 1 to 999,999 and tracks the longest chain found.

Run this. The answer is starting number **837799** with a chain length of **525**.

It will take several seconds. That's the naive version doing its job — computing every chain from scratch, including all the overlapping tails.

---

## Stage 2: Make It Organized

```python
# HELPER FUNCTIONS
def collatz_next(number):
    if number % 2 == 0:
        return number // 2
    else:
        return (3 * number) + 1

def collatz_length(starting_number):
    count = 1
    number = starting_number
    while number != 1:
        number = collatz_next(number)
        count = count + 1
    return count

def longest_collatz_under(limit):
    best_start = 1
    best_length = 1
    for start in range(1, limit):
        length = collatz_length(start)
        if length > best_length:
            best_length = length
            best_start = start
    return best_start, best_length


# MAIN PROGRAM CODE
best_start, best_length = longest_collatz_under(1_000_000)
print(f"Starting number with longest chain: {best_start}")
print(f"Chain length: {best_length}")
```

`collatz_next` expresses the single rule — one step in the sequence. `collatz_length` uses it to count steps. `longest_collatz_under` handles the search. Three separate ideas, three separate functions.

Same answer, same speed. The organization pays off when we modify it for Stage 3.

---

## Stage 3: Memoization — Never Compute the Same Thing Twice

The observation from earlier: chains overlap massively. The tail from 40 to 1 gets recomputed thousands of times as different starting numbers pass through it.

**Memoization** is the solution. The word sounds technical but the concept is simple: keep a dictionary of results you've already computed. Before doing any work, check if you already have the answer. If you do, return it immediately. If you don't, compute it, store it, then return it.

Here's the key insight for this problem: we don't just want to cache the length of complete chains. We want to cache the length from any intermediate value to 1. That way, when computing the chain from 27, the moment we hit 40 we can look up "how many steps from 40 to 1" and stop following the chain.

```python
# HELPER FUNCTIONS

# The cache starts knowing one fact: it takes 1 step to get from 1 to 1
chain_length_cache = {1: 1}

def collatz_length_fast(starting_number):
    # Build the path forward until we hit something we already know
    path_so_far = []
    number = starting_number

    while number not in chain_length_cache:
        path_so_far.append(number)
        if number % 2 == 0:
            number = number // 2
        else:
            number = (3 * number) + 1

    # We hit a cached value — now fill in everything on the path back
    known_length = chain_length_cache[number]
    for value in reversed(path_so_far):
        known_length = known_length + 1
        chain_length_cache[value] = known_length

    return chain_length_cache[starting_number]

def longest_collatz_under_fast(limit):
    best_start = 1
    best_length = 1
    for start in range(1, limit):
        length = collatz_length_fast(start)
        if length > best_length:
            best_length = length
            best_start = start
    return best_start, best_length


# MAIN PROGRAM CODE
best_start, best_length = longest_collatz_under_fast(1_000_000)
print(f"Starting number with longest chain: {best_start}")
print(f"Chain length: {best_length}")
```

Let's trace through what happens for a small example. Say we compute `collatz_length_fast(13)` first:

```
path_so_far = []
Follow chain: 13 → 40 → 20 → 10 → 5 → 16 → 8 → 4 → 2 → 1
1 is in the cache! cache[1] = 1.
path_so_far = [13, 40, 20, 10, 5, 16, 8, 4, 2]

Fill in backwards:
  cache[2]  = 1 + 1 = 2
  cache[4]  = 2 + 1 = 3
  cache[8]  = 3 + 1 = 4
  cache[16] = 4 + 1 = 5
  cache[5]  = 5 + 1 = 6
  cache[10] = 6 + 1 = 7
  cache[20] = 7 + 1 = 8
  cache[40] = 8 + 1 = 9
  cache[13] = 9 + 1 = 10
```

Now when we compute `collatz_length_fast(26)`:

```
Follow chain: 26 → 13
13 is in the cache! cache[13] = 10.
path_so_far = [26]

Fill in backwards:
  cache[26] = 10 + 1 = 11
```

Instead of following 26 all the way to 1 (11 steps), we follow it just one step to 13 and look up the rest. Every previously computed value is free.

The benchmark:

```
Stage 2 (no memoization):  ~9,600 ms
Stage 3 (memoized):        ~1,500 ms
Speedup: ~6x
```

Six times faster — and the cache fills up as we go, so early starting numbers benefit less and later ones benefit more.

> NOTE: *The dictionary `chain_length_cache` is defined outside the function. This means it persists between calls — it keeps growing as we compute more chain lengths. This is intentional. If we created a new empty cache inside the function each call, we'd lose all our stored work. The cache only helps if it survives between function calls.*

---

## The Real Lesson

**Stage 1** translates two simple rules directly into a loop. The Collatz rule is trivial to implement. Finding the longest chain is a straightforward search. The code is clean and the result is correct. The only problem is speed.

**Stage 2** separates the single-step rule from the chain-length function from the search. Each function does one thing. The structure will pay dividends when Stage 3 modifies only the chain-length function.

**Stage 3** introduces memoization — one of the most broadly useful ideas in all of programming. The pattern is always the same: check the cache first, return immediately if found, compute and store if not. This pattern appears in web page caching, database query results, compiled code optimization, machine learning inference, and countless other contexts. Once you see it here, you'll recognize it everywhere.

The deeper lesson: memoization works because the problem has **overlapping subproblems** — the same intermediate values are computed repeatedly from different starting points. Recognizing that overlap is the insight. The cache is just the mechanism that exploits it.

---

## Try It Yourself

**If you're just getting started:** Run Stage 1 and note the time. Then run Stage 3 and compare. After Stage 3 finishes, add a line that prints `len(chain_length_cache)` to see how many chain lengths were stored. How does that number compare to one million?

**Once that's comfortable:** After running Stage 3, try calling `collatz_length_fast(837799)` a second time. How long does it take? What does that tell you about what the cache contains?

**If you want a real challenge:** The Stage 3 cache is a module-level variable — it persists for the life of the program. What would happen if you ran `longest_collatz_under_fast` twice in the same program, with different limits? Would the second run be faster? Why or why not?

---

## What's Next

Problem 15 asks how many routes there are through a 20×20 grid moving only right and down. It introduces **recursion** — functions that call themselves — and then shows how the same memoization technique from this article turns an impossibly slow recursive solution into an instant one. It also reveals a beautiful connection: the answer is a single formula from combinatorics, and understanding why requires seeing all three stages.

---

*All code in this series runs in standard Python — no installation beyond Python itself is required. If you need an IDE to get started, see the recommendations at the end of the Problem 001 article.*
