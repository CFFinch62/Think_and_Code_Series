# Project Euler - The First Problem and What It Actually Teaches

*Problem Solving with Code | Project Euler Problem 001*

---

There is a website called [Project Euler](https://projecteuler.net). It has been around since 2001. It currently hosts over 900 math and programming puzzles, and somewhere north of a million people have registered to attempt them.

The first problem reads like this:

> *If we list all the natural numbers below 10 that are multiples of 3 or 5, we get 3, 5, 6, and 9. The sum of these multiples is 23. Find the sum of all the multiples of 3 or 5 below 1000.*

That's it. That's the whole problem.

If you've never programmed before, your first instinct might be: *I don't know how to do that.* If you've been programming for years, your first instinct might be: *I could knock that out in thirty seconds.* Both of those reactions are interesting — and both of them will lead you somewhere useful by the end of this article.

---

## Why Start Here?

This series is going to work through a carefully chosen set of Project Euler problems. Not all of them — there are hundreds — but a subset selected to cover the most important ideas in programming and mathematical thinking.

We're starting with Problem 1 because it is deliberately simple. Simple enough that we can slow down and watch *how* we solve it, not just whether we solved it. The goal isn't the answer. The answer is 233,168, and now you know it. The goal is everything that happens between reading the problem and getting that number.

Every problem in this series will be solved four ways:

- **Stage 1** — Make it work. One file, no tricks, no imports. Just code that produces the right answer.
- **Stage 2** — Make it organized. Extract the reusable ideas. Start building tools that will be useful again.
- **Stage 3** — Make it faster. Look hard at the algorithm. Sometimes math beats code.
- **Stage 4** — Reach for professional tools. Know when the standard library or an external package is the right call — but only once you understand what it's doing for you.

Problem 1 doesn't need a Stage 4. It barely needs a Stage 3. But the progression here is the gentlest possible introduction to a way of thinking that will matter a great deal later.

**NOTE: If you are a first time programmer you should know right off the bat that Stage 1 is enough for now. The other stages are introduced so you can begin to appreciate a critical thinking process as it applies to problem solving. The truth is many times when the naive (she most straightforward reading of the problem turned directly into code — no shortcuts, no special tricks, just the obvious approach) or brute force (trying every possible answer until you find the right one. It's not pretty, but it works) solutions like Stage 1 are more than enough. Who cares if we can make the code faster when Stage 1 already takes a fraction of a second on a modern computer. However, there may come a time when need a computer to do that simple thing thousands or millions of times to complete its overall purpose. Then all that work to make it faster becomes a must. If you end up liking programming, and do it long enough, this will happen to you and you will be grateful you learned to understand the thinking behind tackling such an issue.** 

---

## Before We Write Any Code: Read the Problem

This sounds obvious. It isn't.

The problem says "multiples of 3 or 5 below 1000." Those three words — *multiples*, *or*, *below* — each carry specific meaning.

**Multiples** means numbers that divide evenly. 6 is a multiple of 3 (because 6 ÷ 3 = 2, no remainder). 7 is not a multiple of 3 (because 7 ÷ 3 = 2 remainder 1).

**Or** means either one or the other — or both. 15 is a multiple of 3 (15 ÷ 3 = 5) and also a multiple of 5 (15 ÷ 5 = 3). It counts once, not twice.

**Below 1000** means we stop at 999. Not 1000. The problem is careful about this, and so should we be.

We haven't written a line of code yet. We've already caught a potential off-by-one error and a potential double-counting error. Both of those would have given us a wrong answer. Reading carefully is the first algorithm.

---

## Stage 1: Make It Work

Here's the most direct translation of that problem into Python:

```python
total = 0

for number in range(1000):
    if number % 3 == 0 or number % 5 == 0:
        total += number

print(f"Sum of multiples of 3 or 5 below 1000: {total}")
```

If you're new to programming, let's walk through this line by line.

`total = 0` creates a storage box called `total` and puts the number zero in it. We'll be adding to it as we go.

`for number in range(1000)` tells the computer to repeat the following steps for every number from 0 to 999. The `range(1000)` function produces the sequence 0, 1, 2, 3 ... all the way to 999. Note: it stops *before* 1000. That's exactly what the problem asked for.

`if number % 3 == 0 or number % 5 == 0` is the check. The `%` symbol is the **modulo operator** — it gives you the remainder after division. So `7 % 3` gives you `1` (because 7 ÷ 3 = 2 remainder 1). If the remainder is zero, the number divides evenly — meaning it's a multiple.

`total += number` means "add n to total." It's shorthand for `total = total + number`.

`print(...)` displays the final result.

Run this. You get **233168**. That's the answer.

The loop runs 1000 times. For each number, it does one or two checks and maybe an addition. Your computer does this in a fraction of a millisecond. Done.

Now — is there anything wrong with this code?

No. It is correct. It is clear. It is fast enough. For a program you're going to run once, this is a completely reasonable solution. Don't let anyone tell you otherwise.

> *Boring and correct beats clever and wrong every time.*

---

## Stage 2: Make It Organized

Stage 1 solves the problem. Stage 2 asks a different question: *what idea did we just express, and can we express it more generally?*

Look at the core of what we wrote. We iterated through numbers below a limit, checked if each was a multiple of anything in a list, and summed the ones that passed. That's not a "Problem 1 solution." That's a reusable operation — **sum of multiples**.

Here's how we make that explicit:

```python
def is_multiple_of_any(number, factors):
    for factor in factors:
        if number % factor == 0:
            return True
    return False

def sum_of_multiples(factors, limit):
    total = 0
    for number in range(limit):
        if is_multiple_of_any(number, factors):
            total += number
    return total

result = sum_of_multiples([3, 5], 1000)
print(f"Sum of multiples of 3 or 5 below 1000: {result}")


NOTE: Once you're comfortable with how these functions work, Python lets you write them in a more compact form. The expanded versions above and the compact versions below do exactly the same thing — the compact form is just a shorthand that experienced programmers prefer for brevity. Don't worry about the shorter form for now. The expanded version is not wrong, not slow, and not something you need to "graduate" out of.


def is_multiple_of_any(number, factors):
    """Return True if number is a multiple of any value in factors."""
    return any(number % factor == 0 for factor in factors)

def sum_of_multiples(factors, limit):
    """Sum all integers below limit that are multiples of any factor."""
    return sum(number for number in range(limit) if is_multiple_of_any(number, factors))

# Same function, different inputs — no rewriting needed.
print(f"Sum of multiples of 2 or 7 below 500: {sum_of_multiples([2, 7], 500)}")
```

We've turned the specific solution into a general tool. The problem becomes a single line: `sum_of_multiples([3, 5], 1000)`.

Why does this matter for a one-time problem? A few reasons.

First, `sum_of_multiples([3, 5], 1000)` reads almost like English. Anyone reading your code can understand what it does without reading the implementation. That's not a luxury — it's how you prevent bugs six months from now when you've forgotten what you wrote.

Second — and we'll come back to this — the pattern of "check each number in a range against a condition and sum the matches" is not unique to Problem 1. You're going to write variations of this pattern many times. Each time you write it as a function, you're building your personal toolkit.

> *When you find yourself writing the same loop structure more than once, that's a function waiting to be born.*

---

## Stage 3: Make It Faster — And Learn Something

Stage 1 is fast enough. So why is there a Stage 3?

Because Stage 3 isn't really about speed. It's about asking a question that most programmers skip: **what is this loop actually computing?**

Our loop is adding up every multiple of 3 and every multiple of 5 below 1000. Let's look at just the multiples of 3:

```
3, 6, 9, 12, ... , 999
```

That's the same as:

```
3×1, 3×2, 3×3, 3×4, ... , 3×333
```

Which is the same as:

```
3 × (1 + 2 + 3 + 4 + ... + 333)
```

And there's a formula for that inner sum. The sum of all integers from 1 to *m* is:

```
m × (m + 1) / 2
```

This is called a **triangular number** — named because you can visualize it as a triangle of dots. With 4 rows, the triangle has 1+2+3+4 = 10 dots. With 333 rows: 333×334/2 = 55,611.

So the sum of all multiples of 3 below 1000 is just `3 × 55,611 = 166,833`. One multiplication. No loop required.

We do the same for multiples of 5 (up to 5×199 = 995), but then we have to subtract the multiples of 15 — because 15 is a multiple of both 3 and 5, and we'd be counting it twice. This is called **inclusion-exclusion**: add both sets, subtract the overlap.

Here's what that looks like in code:

```python
# LIBRARY IMPORTS (Additional native Python that goes beyond the standard library, no additional installation required)
from math import gcd
from itertools import combinations
from functools import reduce

# HELPER FUNCTIONS (You can add these to your own library of reusable code)
def lcm(a, b):
    return a * b // gcd(a, b)

def triangular(m):
    """Sum of 1 + 2 + 3 + ... + m"""
    return m * (m + 1) // 2

def sum_multiples_of(k, limit):
    """Sum of all multiples of k strictly below limit."""
    m = (limit - 1) // k
    return k * triangular(m)

def sum_of_multiples_fast(factors, limit):
    """Closed-form solution using inclusion-exclusion."""
    total = 0
    for r in range(1, len(factors) + 1):
        for combo in combinations(factors, r):
            combined = reduce(lcm, combo)
            sign = (-1) ** (r + 1)
            total += sign * sum_multiples_of(combined, limit)
    return total

# MAIN PROGRAM CODE 
print(sum_of_multiples_fast([3, 5], 1000))  # 233168
```

The answer is the same. It's always the same — that's the test.

Now here's the part that makes this worth doing:

```
Stage 1 loop at 10,000,000:   2,655 ms
Stage 3 formula at 10,000,000:    0.02 ms
Speedup: ~114x
```

The loop version slows down proportionally as the limit grows. The formula version takes the same amount of time whether the limit is 1,000 or 1,000,000,000,000. That's the difference between an algorithm that *scales* and one that doesn't.

We didn't get here by writing faster code. We got here by asking a better question about the problem.

---

## The Real Lesson

Three stages. Three versions of the same solution. Let's be honest about what each one actually teaches.

**Stage 1** teaches you to read a problem carefully, translate it directly into code, and trust that boring is fine. A lot of programming education skips straight to clever. That's backwards. Even expert programmers often write this type of simple version first. It is OK to stop here if you want to.

**Stage 2** teaches you to notice when you've expressed something general, and give it a name. Functions aren't just a way to avoid repeating yourself — they're a way to say "this idea has a name and a shape." That's the beginning of thinking like a software designer. If you want to keep coding you will eventually need to get here.

**Stage 3** teaches you that the loop is not the fundamental thing. The loop is an *implementation* of a mathematical idea. When you ask "what is this loop computing?" often enough, you start to see math hiding inside code — and occasionally you find a way to skip the loop entirely. That skill compounds. If you want to be a really good programmer then you will need to get here, at least for some problems.

---

## Try It Yourself

Before the next article, here are some things worth doing:

**If you're just getting started:** Type out Stage 1 exactly as written. Don't copy and paste — type it. Change the `1000` to `100` and look at the output. Change it to `50`. Make sure you understand why each line exists.

**Once that's comfortable:** Modify Stage 2 to find the sum of multiples of 4 or 6 below 500. Does the code change? Almost nothing should.

**If you want a real challenge:** The triangular number formula `m*(m+1)/2` can be proven visually. Draw a triangle of dots for m=4 and m=5. Can you see why the formula works?

---

## What's Next

Problem 2 introduces the Fibonacci sequence — one of the most famous sequences in mathematics — and demonstrates a pattern that recurs in how we generate and filter sequences of numbers. The optimization in Stage 3 of that one is genuinely surprising, and it comes from noticing something that's been hiding in plain sight.

The problems in this series were chosen to build on each other. The tools we build in early articles will reappear in later ones. Pay attention to the functions — they're your toolkit taking shape.

---

*All code in this series runs in standard Python — no installation of anything beyond Python itself is required.*

This series use the Python programming for its ease of access, low noise syntax, large user community, and plethora of tools and documentation available. Especially for beginners. If you need an IDE ( Integrated Development Environment - basically a code editor and runner) I would recommend any of the following to get started with ( in no specific order):

- Thonny - Free Python IDE for Beginners (https://thonny.org/)
- Mu - Free simple Python editor for beginner programmers. (https://codewith.mu/)
- Online Python - free online IDE for Python (https://www.online-python.com/)
