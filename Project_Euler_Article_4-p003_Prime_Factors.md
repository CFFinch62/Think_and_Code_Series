# The Atoms of Arithmetic

*Problem Solving with Code | Project Euler Problem 003*

---

The third Project Euler problem reads like this:

> *What is the largest prime factor of the number 600,851,475,143?*

That number — 600,851,475,143 — is over six hundred billion. You are not going to factor it by hand. But a computer will find the answer in a fraction of a second, once we give it the right instructions.

This problem introduces **prime numbers** and **prime factorization** — two of the most fundamental ideas in all of mathematics. The function we build here will be the most reused tool in this entire series. Nearly every problem that follows will reach for it.

---

## What Is a Prime Number?

A prime number is a whole number greater than 1 that can only be divided evenly by two numbers: 1 and itself.

2 is prime. Its only divisors are 1 and 2.
3 is prime. Its only divisors are 1 and 3.
4 is *not* prime. It can be divided by 1, 2, and 4.
5 is prime. 6 is not (divisible by 2 and 3). 7 is prime. 8 is not. 9 is not (divisible by 3). 10 is not. 11 is prime.

The primes begin: **2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31...**

They go on forever. There are infinitely many of them, and mathematicians have known this since ancient Greece.

Here is why they matter: **every whole number greater than 1 is either a prime itself, or can be broken down into a unique set of prime factors.** This is called the Fundamental Theorem of Arithmetic, and it is why primes are sometimes called the atoms of arithmetic — just as physical matter is built from atoms, whole numbers are built from primes.

Some examples:

```
12  =  2 × 2 × 3
30  =  2 × 3 × 5
100 =  2 × 2 × 5 × 5
```

The problem asks for the *largest* of those prime building blocks for 600,851,475,143.

---

## Before We Write Any Code: Understand the Approach

How would you find the prime factors of a number by hand? Let's use a small example first: 60.

Start with the smallest prime, 2. Does 2 divide 60? Yes — 60 ÷ 2 = 30. Write down 2, continue with 30.
Does 2 divide 30? Yes — 30 ÷ 2 = 15. Write down 2, continue with 15.
Does 2 divide 15? No. Move to the next prime, 3.
Does 3 divide 15? Yes — 15 ÷ 3 = 5. Write down 3, continue with 5.
Does 3 divide 5? No. Move to 5.
Does 5 divide 5? Yes — 5 ÷ 5 = 1. Write down 5. Done.

Prime factors of 60: **2, 2, 3, 5**. Check: 2 × 2 × 3 × 5 = 60. ✓

This process — trying each possible divisor in order, dividing it out completely before moving on — is called **trial division**. It is the naive, brute force approach to factorization. And for our purposes, it is exactly what we need.

Notice something important about why this works: by the time we're testing whether 4 divides our number, we've already divided out all the 2s. So 4 can never divide evenly into what's left. The same goes for 6 (all 2s and 3s are gone), 9 (all 3s are gone), and so on. Every divisor we actually find *must* be prime — the process guarantees it without us having to check.

---

## Stage 1: Make It Work

```python
number = 600_851_475_143
largest = 1
divisor = 2

while divisor * divisor <= number:
    while number % divisor == 0:
        largest = divisor
        number = number // divisor
    divisor = divisor + 1

if number > 1:
    largest = number

print(f"Largest prime factor of 600,851,475,143: {largest}")
```

Let's walk through this carefully. There are two loops nested inside each other, and one important idea that needs explaining before the loops make sense.

**Why `divisor * divisor <= number`?**

This is the most important line in the program, and it's worth slowing down for.

If a number has a factor larger than its square root, that factor must be paired with one *smaller* than the square root. For example, 36 has factors 4 and 9. Notice that 4 × 9 = 36, and 4 is below √36 = 6 while 9 is above it. They come in pairs — one small, one large.

This means: if we've checked all divisors up to the square root and found nothing, the number itself must be prime. We don't need to check any further.

For our number, √600,851,475,143 ≈ 775,146. Instead of checking all 600 billion potential divisors, we only need to check the first 775,000 or so. That's still a lot — but it's a fraction of the original problem size.

We write `divisor * divisor <= number` rather than `divisor <= sqrt(number)` to avoid the complications of floating-point square root calculations. Multiplying two integers is exact. Square roots of large numbers in floating point can have tiny errors that cause bugs. 

> NOTE: *This is a highly technical point for a beginner, so skip it if it makes you twitch. However, it is something that will save you lots of trouble and debugging time in the future if you learn about and remember it*.

**The outer loop** advances `divisor` from 2 upward, one step at a time.

**The inner loop** divides `number` by `divisor` repeatedly for as long as it divides evenly. Each time it does, we record `divisor` as the latest largest factor found, and shrink `number` by dividing it out.

Here's the key insight: **`number` shrinks as we go.** We're not testing divisors against the original 600,851,475,143. Every time we divide out a factor (**trial division**), the remaining `number` gets smaller — and so does the square root we're working toward. The loop terminates much earlier than you might expect.

**After the loops**, if `number` is still greater than 1, then whatever remains is itself a prime — one that was too large to be caught by any divisor we tested. It becomes the largest factor.

Run this. You get **6857**. That's the answer.

---

## Stage 2: Make It Organized

This is the article where your personal toolkit begins in earnest.

`prime_factors` is the single most reused function in this entire series. We're going to build it once, build it right, and reach for it in problem after problem going forward.

```python
# HELPER FUNCTIONS
def prime_factors(number):
    factors = []
    divisor = 2

    while divisor * divisor <= number:
        while number % divisor == 0:
            factors.append(divisor)
            number = number // divisor
        divisor = divisor + 1

    if number > 1:
        factors.append(number)

    return factors

def largest_prime_factor(number):
    factors = prime_factors(number)
    if len(factors) == 0:
        return number
    return max(factors)


# MAIN PROGRAM CODE
result = largest_prime_factor(600_851_475_143)
print(f"Largest prime factor: {result}")
print(f"All prime factors: {prime_factors(600_851_475_143)}")
```

`prime_factors` returns the complete list of prime factors, with repetition. For 12 it returns `[2, 2, 3]`. For 600,851,475,143 it returns `[71, 839, 1471, 6857]`.

`largest_prime_factor` asks `prime_factors` for the full list and returns the largest entry. Each function has exactly one job.

Run it and look at the full output:

```
Largest prime factor: 6857
All prime factors: [71, 839, 1471, 6857]
```

Check: 71 × 839 × 1471 × 6857 = 600,851,475,143. Every factor is prime. The Fundamental Theorem of Arithmetic, confirmed.

> *Build your tools carefully. `prime_factors` will appear in solutions to problems 5, 10, 12, 21, 23, and many others. Every minute spent understanding it here saves time later.*

---

## Stage 3: Make It Faster — Cut the Work in Half

The Stage 2 solution tests every integer from 2 upward. But most of those integers are even numbers — and no even number greater than 2 can possibly be prime. If 2 doesn't divide our number, then 4, 6, 8, 10... none of them will either, because they're all multiples of 2 and we've already divided out every 2.

The optimization: **handle 2 as a special case first, then step through odd numbers only.**

```python
# HELPER FUNCTIONS
def prime_factors_optimized(number):
    factors = []

    # Handle factor 2 separately
    while number % 2 == 0:
        factors.append(2)
        number = number // 2

    # Now number is odd — only odd divisors can divide it
    divisor = 3
    while divisor * divisor <= number:
        while number % divisor == 0:
            factors.append(divisor)
            number = number // divisor
        divisor = divisor + 2

    if number > 1:
        factors.append(number)

    return factors


# MAIN PROGRAM CODE
result = max(prime_factors_optimized(600_851_475_143))
print(f"Largest prime factor: {result}")
```

The only structural change: we handle 2 before the main loop, start `divisor` at 3, and advance by 2 instead of 1. Two lines changed. Half the work eliminated.

Here's what that looks like in practice:

```
Stage 2 (every integer):   1,470 divisor checks
Stage 3 (odd only):          735 divisor checks
Reduction: 2x fewer checks
```

Benchmark over 1,000 runs:
```
Stage 2: 109 ms
Stage 3:  50 ms
Speedup: ~2x
```

The speedup is exactly what the math predicts — half the divisors checked, half the time. No surprises.

For this particular number the raw time is already tiny. But this pattern — **handle the smallest prime separately, then skip its multiples** — is one you'll apply again at larger scale. In Problem 10, when we're working with numbers up to two million, it matters considerably more.

**Why not go further?** After handling 2, you could also handle 3 separately and step through numbers of the form 6k ± 1 (the only candidates not eliminated by 2 or 3). That would eliminate another third of the candidates. We won't do that here — two lines of change for a 2x speedup is an excellent return, and the pattern is clean and memorable. Know when to stop optimizing.

---

## The Real Lesson

**Stage 1** introduces trial division and two ideas that will recur throughout this series: the square root bound (you only need to check up to √n), and the shrinking remainder (dividing out factors as you go makes the problem smaller). Neither requires advanced mathematics — just careful thinking about what the loop is actually doing.

**Stage 2** produces a highly reusable library function. `prime_factors` is not a solution to Problem 3 — it's a tool that Problem 3 happens to use. There's a difference, and it matters. When you build a function that solves a *class* of problems rather than a specific one, you're thinking like a programmer rather than just writing code.

**Stage 3** demonstrates that a two-line change grounded in a simple observation — even numbers greater than 2 are never prime — cuts the work in half. The optimization required no new algorithm, no advanced data structures, no mathematics beyond what a ten-year-old knows. It required *noticing*.

---

## Try It Yourself

**If you're just getting started:** Run Stage 2 and look at the output for a few small numbers. Try `prime_factors(12)`, `prime_factors(100)`, `prime_factors(97)`. What does the output tell you about 97? (Hint: what does it mean if `prime_factors` returns a list with only one element?)

**Once that's comfortable:** The number 2,520 is the smallest number divisible by all integers from 1 to 10. Verify this by using `prime_factors(2520)` to find its factors, then think about why those factors guarantee divisibility by every number from 1 to 10.

**If you want a real challenge:** What happens if you call `prime_factors(1)`? What about `prime_factors(0)`? What about `prime_factors(2)`? Does the function handle all of these correctly? If not, what would you add to make it more robust?

---

## What's Next

Problem 4 introduces **palindromes** and a technique that will become a recurring theme: searching in the right direction. The brute force solution checks 810,000 products. A small observation about where to start and when to stop reduces that to about 3,000. The speedup comes entirely from asking "which end should I start from?" before writing a single line of code.

---

*All code in this series runs in standard Python — no installation beyond Python itself is required. If you need an IDE to get started, see the recommendations at the end of the Problem 001 article.*
