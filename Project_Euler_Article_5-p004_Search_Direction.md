# Which Way Should You Search?

*Problem Solving with Code | Project Euler Problem 004*

------

The fourth Project Euler problem reads like this:

> *A palindromic number reads the same both ways. The largest palindrome made from the product of two 2-digit numbers is 9009 = 91 × 99. Find the largest palindrome made from the product of two 3-digit numbers.*

Short problem statement. Interesting problem. And a Stage 3 optimization that comes entirely from asking one question before writing a single line of code: *which direction should I search?*

------

## What Is a Palindrome?

A palindrome is something that reads the same forwards and backwards.

Words: **racecar**, **level**, **madam**, **noon**. Sentences: *"A man, a plan, a canal — Panama."* Numbers: **9009**, **121**, **906609**.

For numbers, the test is simple: reverse the digits and check if you get the same number back. 121 reversed is 121 — palindrome. 123 reversed is 321 — not a palindrome.

The problem tells us 9009 is the largest palindrome from the product of two 2-digit numbers (91 × 99 = 9009). Our job is to find the equivalent for the product of two 3-digit numbers, where the factors range from 100 to 999.

------

## Before We Write Any Code: Think About Scale

How many products are there to check?

Three-digit numbers run from 100 to 999 — that's 900 numbers. If we multiply every 3-digit number by every other 3-digit number, that's 900 × 900 = 810,000 combinations.

That's a lot, but a modern computer can check 810,000 products in well under a second. So Stage 1 — brute force, check everything — is going to work fine here. The interesting question is whether we can do it with far fewer checks by being smarter about where we look.

We'll come back to that in Stage 3.

------

## Stage 1: Make It Work

First we need a way to check whether a number is a palindrome. The simplest approach: convert it to a string and compare it to its reverse.

```python
def is_palindrome(number):
    number_as_text = str(number)
    reversed_text = number_as_text[::-1]
    if number_as_text == reversed_text:
        return True
    else:
        return False
```

`str(number)` converts the number to its text representation — 9009 becomes the string `"9009"`.

`number_as_text[::-1]` reverses the string. The `[::-1]` is a Python slice — it means "give me all the characters, stepping backwards." So `"9009"[::-1]` produces `"9009"`, and `"1234"[::-1]` produces `"4321"`.

> NOTE: *The `[::-1]` notation is a compact Python shortcut. If it looks like a mystery, here is what it's doing in plain steps:*
>
> ```python
> def is_palindrome(number):
>     number_as_text = str(number)
>     reversed_text = ""
>     for character in number_as_text:
>         reversed_text = character + reversed_text
>     if number_as_text == reversed_text:
>         return True
>     else:
>         return False
> ```
>
> *Both versions do the same thing. The `[::-1]` is just a shorthand Python provides for reversing sequences. Use whichever version you find clearer.*

Now the search — two nested loops, one for each factor:

```python
largest = 0

for first in range(100, 1000):
    for second in range(first, 1000):
        product = first * second
        if is_palindrome(product) == True:
            if product > largest:
                largest = product

print(f"Largest palindrome from two 3-digit numbers: {largest}")
```

The **outer loop** runs `first` from 100 to 999. The **inner loop** runs `second` from `first` to 999.

Why does the inner loop start at `first` rather than 100? Because 100 × 200 and 200 × 100 are the same product. Starting `second` at `first` means we never check the same pair twice — cutting the work roughly in half without missing anything.

For each pair, we compute the product, check if it's a palindrome, and if so check whether it's larger than the current best.

Run this. You get **906609**. That's the answer.

The nested loop structure is new in this series. Think of it as a grid: `first` selects a row, `second` selects a column, and together they select every cell in the upper-right triangle of the grid. Every pair of 3-digit numbers appears exactly once.

------

## Stage 2: Make It Organized

Two ideas to separate: the palindrome test and the search. Once separated, both become reusable.

```python
# HELPER FUNCTIONS
def is_palindrome(number):
    number_as_text = str(number)
    reversed_text = number_as_text[::-1]
    if number_as_text == reversed_text:
        return True
    else:
        return False

def largest_palindrome_product(digit_count):
    lowest = 10 ** (digit_count - 1)
    highest = 10 ** digit_count
    largest = 0

    for first in range(lowest, highest):
        for second in range(first, highest):
            product = first * second
            if is_palindrome(product) == True:
                if product > largest:
                    largest = product

    return largest


# MAIN PROGRAM CODE
result = largest_palindrome_product(3)
print(f"Largest palindrome from two 3-digit numbers: {result}")

# Same function works for 2-digit numbers
print(f"Largest palindrome from two 2-digit numbers: {largest_palindrome_product(2)}")
```

`lowest` and `highest` are calculated from `digit_count` rather than being written in as fixed numbers. For 3 digits: `10 ** 2 = 100` and `10 ** 3 = 1000`. For 2 digits: `10 ** 1 = 10` and `10 ** 2 = 100`. The function works for any digit count without modification.

The second print line confirms this — and also verifies the example given in the problem statement (the answer for 2-digit numbers should be 9009).

> *A number written directly into code that has no explanation is called a **magic number**. `range(100, 1000)` is a magic number — a future reader has to guess why 100 and 1000 were chosen. Replacing them with `lowest` and `highest` calculated from `digit_count` removes the mystery.*

------

## Stage 3: Make It Faster — Ask a Better Question First

Stage 1 checks 810,000 products, bottom to top, and remembers the largest palindrome it finds along the way. It works perfectly.

But think about what we're actually looking for: the *largest* palindrome. We're searching upward through products hoping to find it, with no way to know we've found it until we've checked everything.

What if we searched *downward* instead — starting from the largest possible products and working toward smaller ones? Then the first palindrome we find is a candidate for the answer, and we can use it as a cutoff: any product smaller than our current best is irrelevant. We can stop checking it immediately.

This is called **pruning** — cutting off branches of the search that can't possibly lead to a better answer. It's one of the most broadly useful ideas in computer science.

Here's how it looks in code:

```python
# HELPER FUNCTIONS
def is_palindrome(number):
    number_as_text = str(number)
    reversed_text = number_as_text[::-1]
    if number_as_text == reversed_text:
        return True
    else:
        return False

def largest_palindrome_product_fast(digit_count):
    lowest = 10 ** (digit_count - 1)
    highest = (10 ** digit_count) - 1
    best = 0
    products_checked = 0

    for first in range(highest, lowest - 1, -1):
        if first * highest < best:
            break
        for second in range(highest, first - 1, -1):
            product = first * second
            if product < best:
                break
            products_checked = products_checked + 1
            if is_palindrome(product) == True:
                best = product

    return best, products_checked


# MAIN PROGRAM CODE
answer, checked = largest_palindrome_product_fast(3)
print(f"Largest palindrome from two 3-digit numbers: {answer}")
print(f"Products checked: {checked}")
```

The loops now run in reverse — `range(highest, lowest - 1, -1)` counts down from 999 to 100. The `-1` at the end of `range()` is the step size: move backward by 1 each time.

Two pruning conditions do the work:

**Inner loop prune:** `if product < best: break` Once `product` drops below our current best, making `second` smaller can only make it worse. Stop the inner loop immediately.

**Outer loop prune:** `if first * highest < best: break` The best possible product for this value of `first` is `first × 999`. If even that can't beat our current best, no value of `second` will help. Stop the outer loop entirely.

The results:

```
Stage 1/2: 810,000 products checked
Stage 3:     3,225 products checked

Benchmark (100 runs each):
  Stage 2 (bottom-up, no pruning):  6,142 ms
  Stage 3 (top-down, pruned):          93 ms
  Speedup: ~66x
```

Three thousand products instead of eight hundred thousand. Sixty-six times faster. The algorithm didn't change — the search strategy did.

> *The biggest win came from search direction, not from a better algorithm. Asking "where should I start?" and "when can I stop?" is often worth more than any code trick.*

------

## The Real Lesson

**Stage 1** introduces nested loops — two counters working together to cover every pair of values in a range. It also introduces the palindrome check as a string operation: convert to text, reverse, compare. Simple and correct.

**Stage 2** removes the magic numbers. `100` and `1000` become `lowest` and `highest`, calculated from a `digit_count` parameter. The function now works for any digit count. This is the difference between a solution and a tool.

**Stage 3** teaches two things that live at the heart of algorithm design:

*Search direction matters.* If you're looking for the largest something, start from the large end. The first match you find gives you information you can use to eliminate everything smaller.

*Pruning is powerful.* Once you know a branch of the search can't beat your current best, cut it off. You don't need a fancy data structure or a new algorithm — you just need to ask "can anything down this path help me?" before going down it.

The 66x speedup came from two `break` statements and reversing two loops. That's it.

------

## Try It Yourself

**If you're just getting started:** Run Stage 1 and verify the answer is 906609. Then check it manually: 913 × 993 = 906609. Reverse 906609 — is it a palindrome?

**Once that's comfortable:** Modify Stage 2 to find the largest palindrome from two 4-digit numbers. What is the only thing that needs to change in the function call? Does the function handle it correctly?

**If you want a real challenge:** The `is_palindrome` function converts the number to a string to check it. Can you write a version that checks purely with arithmetic — no string conversion? Think about how to extract and compare digits using division and the modulo operator. (Hint: how would you find the last digit of a number? How would you find the first?)

------

## What's Next

Problem 8 gives us a string of 1,000 digits and asks for the largest product of any 13 consecutive digits. It introduces the **sliding window** — one of the most widely used patterns in all of programming — and demonstrates why maintaining a running value and sliding it forward can be much more efficient than recomputing it from scratch each time.

------

*All code in this series runs in standard Python — no installation beyond Python itself is required. If you need an IDE to get started, see the recommendations at the end of the Problem 001 article.*
