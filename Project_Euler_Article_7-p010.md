# When the Naive Approach Hits a Wall

*Problem Solving with Code | Project Euler Problem 010*

---

The tenth Project Euler problem reads like this:

> *The sum of the primes below 10 is 2 + 3 + 5 + 7 = 17. Find the sum of all the primes below two million.*

This problem looks simple. We already have a working `is_prime` function from Problem 3. We could just call it two million times and sum the results.

Try it. Let it run. Notice the wait.

That wait is the lesson. Problem 10 is the problem where trial division — the approach that worked perfectly in Problem 3 — finally shows its limits. And the solution introduces an algorithm that is over two thousand years old, still used today, and genuinely elegant: the **Sieve of Eratosthenes**.

---

## What We Already Know

From Problem 3, we have the concept of trial division: to test whether a number is prime, try dividing it by every integer up to its square root. If nothing divides it evenly, it's prime.

That works. For a single number — even a large one — it's fast. The trouble is we don't need to test one number. We need to test all 2,000,000 of them.

For each number up to 2,000,000, trial division does roughly √n work. For n = 2,000,000, that's about 1,414 checks per number. Two million numbers × 1,414 checks each = nearly three billion operations. On a modern computer this takes somewhere between 3 and 10 seconds depending on your hardware.

That's not unusable — but it's noticeably slow for such a simple-sounding question. And it points to a deeper issue: **we're solving the same sub-problems over and over again, independently, with no shared work between them.**

---

## Stage 1: Make It Work

```python
import math

def is_prime(number):
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor = divisor + 2
    return True

total = 0
for number in range(2, 2_000_000):
    if is_prime(number) == True:
        total = total + number

print(f"Sum of all primes below 2,000,000: {total}")
```

This is exactly the `is_prime` function from Problem 3, applied to every number from 2 to 1,999,999. It is correct. It will run. It will just take a while.

Run it. Note how long it takes. Write that number down. You'll want to compare it to Stage 3.

The answer is **142,913,828,922**.

---

## Stage 2: Make It Organized

```python
import math

# HELPER FUNCTIONS
def is_prime(number):
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor = divisor + 2
    return True

def primes_up_to(limit):
    prime_list = []
    for number in range(2, limit):
        if is_prime(number) == True:
            prime_list.append(number)
    return prime_list

def sum_of_primes(limit):
    total = 0
    for prime in primes_up_to(limit):
        total = total + prime
    return total


# MAIN PROGRAM CODE
result = sum_of_primes(2_000_000)
print(f"Sum of all primes below 2,000,000: {result}")
```

`primes_up_to` builds and returns the complete list of primes below the limit. `sum_of_primes` asks for that list and adds them up. Same answer, same speed, better organized.

Notice that `primes_up_to` is a genuinely useful general-purpose function. It will reappear in this series.

---

## Stage 3: The Sieve of Eratosthenes

This algorithm was described by the Greek mathematician Eratosthenes around 240 BC. It has been in continuous use ever since. It is one of the oldest known algorithms that is still practically relevant.

The key question it answers differently from trial division is this: **instead of asking "is this number prime?" for each number one at a time, what if we marked all the composite numbers at once?**

Here's the idea in plain English:

1. Write down all numbers from 2 to your limit. Assume all of them are prime to start.
2. Start at 2. It's prime. Now cross out every multiple of 2: 4, 6, 8, 10 ... They're definitely not prime.
3. Move to 3. It's still unmarked, so it's prime. Cross out every multiple of 3: 6, 9, 12, 15 ...
4. Move to 4. Already crossed out. Skip it.
5. Move to 5. Still unmarked — prime. Cross out multiples of 5: 10, 15, 20 ...
6. Continue until you've processed every number up to the square root of your limit.
7. Every number still unmarked is prime.

The key efficiency: when we find a prime p, we start crossing out multiples at p × p, not at 2 × p. Why? Because 2p, 3p, 4p... were already crossed out when we processed 2, 3, 4... We never do work twice.

Let's trace a small example — find all primes below 30:

```
Start:  2  3  4  5  6  7  8  9  10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29

Cross out multiples of 2 (starting at 4):
        2  3  X  5  X  7  X  9  X  11 X  13 X  15 X  17 X  19 X  21 X  23 X  25 X  27 X  29

Cross out multiples of 3 (starting at 9):
        2  3  X  5  X  7  X  X  X  11 X  13 X  X  X  17 X  19 X  X  X  23 X  25 X  X  X  29

Cross out multiples of 5 (starting at 25):
        2  3  X  5  X  7  X  X  X  11 X  13 X  X  X  17 X  19 X  X  X  23 X  X  X  X  X  29

√30 ≈ 5.5, so we stop here.

Primes: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29
```

Here's the code:

```python
# LIBRARY IMPORTS
import math
import time

# HELPER FUNCTIONS
def sieve_of_eratosthenes(limit):
    # Create a list where index represents the number
    # True means "still think it's prime", False means "crossed out"
    is_prime = []
    for index in range(limit):
        is_prime.append(True)

    # 0 and 1 are not prime by definition
    is_prime[0] = False
    is_prime[1] = False

    # For each number up to the square root of limit
    candidate = 2
    while candidate * candidate < limit:
        if is_prime[candidate] == True:
            # Cross out all multiples of candidate, starting at candidate squared
            multiple = candidate * candidate
            while multiple < limit:
                is_prime[multiple] = False
                multiple = multiple + candidate
        candidate = candidate + 1

    # Collect everything still marked True
    prime_list = []
    for number in range(limit):
        if is_prime[number] == True:
            prime_list.append(number)

    return prime_list

def sum_of_primes_sieve(limit):
    total = 0
    for prime in sieve_of_eratosthenes(limit):
        total = total + prime
    return total


# MAIN PROGRAM CODE
result = sum_of_primes_sieve(2_000_000)
print(f"Sum of all primes below 2,000,000: {result}")
```

Same answer: **142,913,828,922**.

Now the benchmark:

```
Stage 2 (trial division):   ~3,000 ms
Stage 3 (sieve):              ~186 ms
Speedup: ~16x
```

Sixteen times faster. And the gap widens dramatically as the limit grows. At ten million the sieve is over 100 times faster. The trial division approach gets slower and slower relative to the sieve because their underlying complexity is fundamentally different.

> *Trial division asks the same question — "is this number prime?" — two million times independently, with no shared work between them. The sieve shares work across all numbers simultaneously. Once you mark the multiples of 5, every number in the list benefits from that work. That shared work is what makes it fast.*

---

## The Real Lesson

**Stage 1** puts a familiar tool — `is_prime` from Problem 3 — to work at scale, and lets you feel where it breaks down. That experience is important. You can't appreciate why the sieve exists until you've waited for trial division to finish.

**Stage 2** organizes the trial division approach into clean reusable functions. `primes_up_to` is a tool that will appear again in this series regardless of which algorithm backs it.

**Stage 3** introduces the Sieve of Eratosthenes — one of the oldest algorithms still in practical use. Its core idea is different in kind from trial division: instead of testing each number in isolation, it propagates information across all numbers at once. That shift from "test independently" to "share work globally" is a pattern you'll encounter again in dynamic programming, graph algorithms, and many other areas.

The sieve is also your first example of a **lookup table** — a data structure you build once and then query cheaply, rather than recomputing the same thing each time. We pre-mark all composites, then just look up the result. That pattern is everywhere in real software.

---

## Try It Yourself

**If you're just getting started:** Run Stage 1 and note how long it takes on your machine. Then run Stage 3 and compare. The difference you feel is the difference between O(n√n) and O(n log log n) — you don't need to know what those mean to feel which one is better.

**Once that's comfortable:** Modify `sieve_of_eratosthenes` to return not a list of primes but the `is_prime` list itself — a direct lookup table where `is_prime[n]` tells you immediately whether n is prime. How would that change `sum_of_primes_sieve`? What problems might a lookup table like that be useful for?

**If you want a real challenge:** The sieve as written uses one list entry per number. For two million numbers that's two million list entries. Can you think of a way to use half the memory by only tracking odd numbers? What would you need to handle the number 2 separately?

---

## What's Next

Problem 14 introduces the Collatz sequence — a deceptively simple rule that produces chains of unpredictable length — and demonstrates **memoization**: the technique of storing results you've already computed so you never compute them twice. It's the same core idea as the sieve's shared work, expressed in a different form. And it produces a speedup that will feel satisfying once you see it.

---

*All code in this series runs in standard Python — no installation beyond Python itself is required. If you need an IDE to get started, see the recommendations at the end of the Problem 001 article.*
