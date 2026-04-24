# The Sliding Window

*Problem Solving with Code | Project Euler Problem 008*

------

The eighth Project Euler problem reads like this:

> *The four adjacent digits in the 1000-digit number that have the greatest product are 9 × 9 × 8 × 9 = 5832. Find the thirteen adjacent digits in the 1000-digit number that have the greatest product. What is the value of this product?*

The 1000-digit number is provided as part of the problem. It's a long string of digits with no special structure — just raw numerical data. Our job is to slide a window of 13 digits across it, compute the product at each position, and find the maximum.

This problem introduces the **sliding window** — one of the most broadly useful patterns in all of programming. Once you recognize it, you'll see it everywhere.

------

## The Data

Here is the 1000-digit number we're working with:

```
73167176531330624919225119674426574742355349194934
96983520312774506326239578318016984801869478851843
85861560789112949495459501737958331952853208805511
12540698747158523863050715693290962295227443043557
66896648950445244523161731856403098711121722383113
62229893423380308135336276614282806444486645238749
30358907296290491560440772390713810515859307960866
70172427121883998797908792274921901699720888093776
65727333001053367881220235421809751254540594752243
52584907711670556013604839586446706324415722155397
53697817977846174064955149290862569321978468622482
83972241375657056057490261407972968652414535100474
82166370484403199890008895243450658541227588666881
16427171479924442928230863465674813919123162824586
17866458359124566529476545682848912883142607690042
24219022671055626321111109370544217506941658960408
07198403850962455444362981230987879927244284909188
84580156166097919133875499200524063689912560717606
05886116467109405077541002256983155200055935729725
71636269561882670428252483600823257530420752963450
```

In our program we'll store this as a string of characters — digits treated as text, not as a number. That's a new idea worth pausing on.

A string like `"9731"` is four characters: `'9'`, `'7'`, `'3'`, `'1'`. Python doesn't know or care that they look like digits. To do arithmetic with them we have to convert each character to an integer with `int()`. So `int('9')` gives us the number 9, and `int('9') * int('3')` gives us 27.

Why store it as a string at all? Because strings are easy to slice — to cut out a piece of. We'll use that heavily.

------

## What Is a Sliding Window?

Imagine a piece of paper with a long row of numbers printed on it. Now imagine cutting a rectangular hole in a separate piece of cardboard — just big enough to show 13 digits at a time. Place the cardboard over the left end of the paper. You can see the first 13 digits through the hole. Now slide the cardboard one position to the right. You see digits 2 through 14. Slide again — digits 3 through 15. Keep going until the window reaches the right end.

At each position, you're looking at exactly 13 consecutive digits. That's the sliding window. The window size stays fixed. The position moves.

```
Digit string:  7 3 1 6 7 1 7 6 5 3 1 3 3 0 6 2 4 ...
               [___________window___________]
Position 0:     7 3 1 6 7 1 7 6 5 3 1 3 3     product = 7×3×1×6×7×1×7×6×5×3×1×3×3

               [___________window___________]
Position 1:       3 1 6 7 1 7 6 5 3 1 3 3 0   product = 3×1×6×7×1×7×6×5×3×1×3×3×0
```

There are 1000 − 13 + 1 = 988 positions to check. At each position we compute the product of 13 digits and track the largest we've seen.

------

## Stage 1: Make It Work

```python
DATA = (
    "73167176531330624919225119674426574742355349194934"
    "96983520312774506326239578318016984801869478851843"
    "85861560789112949495459501737958331952853208805511"
    "12540698747158523863050715693290962295227443043557"
    "66896648950445244523161731856403098711121722383113"
    "62229893423380308135336276614282806444486645238749"
    "30358907296290491560440772390713810515859307960866"
    "70172427121883998797908792274921901699720888093776"
    "65727333001053367881220235421809751254540594752243"
    "52584907711670556013604839586446706324415722155397"
    "53697817977846174064955149290862569321978468622482"
    "83972241375657056057490261407972968652414535100474"
    "82166370484403199890008895243450658541227588666881"
    "16427171479924442928230863465674813919123162824586"
    "17866458359124566529476545682848912883142607690042"
    "24219022671055626321111109370544217506941658960408"
    "07198403850962455444362981230987879927244284909188"
    "84580156166097919133875499200524063689912560717606"
    "05886116467109405077541002256983155200055935729725"
    "71636269561882670428252483600823257530420752963450"
)

WINDOW_SIZE = 13
best = 0

for position in range(len(DATA) - WINDOW_SIZE + 1):
    product = 1
    for character in DATA[position : position + WINDOW_SIZE]:
        product = product * int(character)
    if product > best:
        best = product

print(f"Greatest product of {WINDOW_SIZE} adjacent digits: {best}")
```

`len(DATA)` gives us the total number of characters in the string — 1000. The outer loop runs from position 0 to position 987 (1000 − 13 + 1 = 988 positions total).

`DATA[position : position + WINDOW_SIZE]` is a **string slice** — it extracts a portion of the string from one index to another.

> NOTE: *String slicing uses the format `string[start : end]` where `start` is the index of the first character to include and `end` is the index to stop before (not include). So `DATA[0:13]` gives us the first 13 characters — indices 0 through 12. `DATA[1:14]` gives us indices 1 through 13. As the window slides right, both the start and end move together by one position each step.*
>
> *The expanded version of this extraction, without slicing, would look like:*
>
> ```python
> window_digits = []
> for offset in range(WINDOW_SIZE):
>     window_digits.append(DATA[position + offset])
> ```
>
> *The slice `DATA[position : position + WINDOW_SIZE]` does exactly this in one compact expression.*

The inner loop converts each character in the window to an integer and multiplies them together into `product`. If the result beats the current `best`, we update `best`.

Run this. You get **23514624000**. That's the answer.

------

## Stage 2: Make It Organized

Two ideas to separate: converting the raw data string into a usable list of integers, and the sliding window search itself.

```python
# DATA
DATA = (
    "73167176531330624919225119674426574742355349194934"
    "96983520312774506326239578318016984801869478851843"
    "85861560789112949495459501737958331952853208805511"
    "12540698747158523863050715693290962295227443043557"
    "66896648950445244523161731856403098711121722383113"
    "62229893423380308135336276614282806444486645238749"
    "30358907296290491560440772390713810515859307960866"
    "70172427121883998797908792274921901699720888093776"
    "65727333001053367881220235421809751254540594752243"
    "52584907711670556013604839586446706324415722155397"
    "53697817977846174064955149290862569321978468622482"
    "83972241375657056057490261407972968652414535100474"
    "82166370484403199890008895243450658541227588666881"
    "16427171479924442928230863465674813919123162824586"
    "17866458359124566529476545682848912883142607690042"
    "24219022671055626321111109370544217506941658960408"
    "07198403850962455444362981230987879927244284909188"
    "84580156166097919133875499200524063689912560717606"
    "05886116467109405077541002256983155200055935729725"
    "71636269561882670428252483600823257530420752963450"
)

# HELPER FUNCTIONS
def digits_from_string(text):
    digit_list = []
    for character in text:
        if character.isdigit():
            digit_list.append(int(character))
    return digit_list

def max_window_product(digit_list, window_size):
    best = 0
    for position in range(len(digit_list) - window_size + 1):
        product = 1
        for digit in digit_list[position : position + window_size]:
            product = product * digit
        if product > best:
            best = product
    return best


# MAIN PROGRAM CODE
digits = digits_from_string(DATA)
result = max_window_product(digits, 13)
print(f"Greatest product of 13 adjacent digits: {result}")
```

`digits_from_string` converts the raw text data into a clean list of integers. It uses `character.isdigit()` to skip anything that isn't a digit — useful if the data ever contains spaces or line breaks.

`max_window_product` knows nothing about Project Euler. It takes any list of digits and any window size. This exact function could be used to find the highest-scoring 5-card hand in a sequence of card values, the busiest 7-day period in a year of daily counts, or the loudest 10-millisecond burst in an audio recording. The sliding window pattern is that general.

------

## Stage 3: Make It Faster — Two Observations About the Data

Stage 2 recomputes the product from scratch at every window position. For a window of size 13, that's 13 multiplications per step, 988 steps, nearly 13,000 multiplications total.

Can we do better? Two observations help.

**Observation 1: Zeros kill products immediately.**

Any window containing a zero has a product of zero. No matter what the other 12 digits are, multiplying by zero gives zero. Yet Stage 2 dutifully multiplies all 13 digits anyway.

About 10% of digits in any random sequence are zeros. Every zero we encounter means we can skip computing the full product for that window — and for every window that overlaps with it. This is an observation about the *data*, not the algorithm. Real-world data often has properties like this that can be exploited.

**Observation 2: Sliding one step is mostly the same product.**

When the window moves one position to the right, one digit leaves on the left and one digit enters on the right. Everything in the middle stays the same.

With a small example — digits `[3, 4, 2, 6, 5]`, window size 3:

```
Position 0: [3, 4, 2]  product = 3 × 4 × 2 = 24
Position 1:    [4, 2, 6]  product = 4 × 2 × 6 = 48
```

Moving from position 0 to position 1: `3` left, `6` entered. Instead of recomputing `4 × 2 × 6` from scratch, we could do: `24 ÷ 3 × 6 = 48`. Divide out the leaving digit, multiply in the arriving digit. One division and one multiplication instead of 13 multiplications.

The catch: this only works when no zeros are in the window. Division by zero is undefined, and a zero anywhere in the window makes the product zero regardless.

So the Stage 3 strategy is: track how many zeros are currently in the window. When the count is zero, use the divide-and-multiply shortcut. When it's greater than zero, the product is zero and we skip the math entirely. When a zero leaves the window and the count drops back to zero, recompute once from scratch to get a fresh starting product.

```python
# HELPER FUNCTIONS
def digits_from_string(text):
    digit_list = []
    for character in text:
        if character.isdigit():
            digit_list.append(int(character))
    return digit_list

def max_window_product_fast(digit_list, window_size):
    total_digits = len(digit_list)
    if total_digits < window_size:
        return 0

    # Count zeros in the first window and compute its product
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

    # Slide the window forward one step at a time
    for position in range(1, total_digits - window_size + 1):
        outgoing = digit_list[position - 1]
        incoming = digit_list[position + window_size - 1]

        # Update zero count as window shifts
        if outgoing == 0:
            zero_count = zero_count - 1
        if incoming == 0:
            zero_count = zero_count + 1

        if zero_count > 0:
            # Window contains a zero — product is zero, skip math
            current_product = 0
        elif outgoing == 0:
            # Just recovered from a zero window — recompute fresh
            current_product = 1
            for digit in digit_list[position : position + window_size]:
                current_product = current_product * digit
        else:
            # No zeros involved — use the slide shortcut
            current_product = (current_product // outgoing) * incoming

        if current_product > best:
            best = current_product

    return best


# MAIN PROGRAM CODE
digits = digits_from_string(DATA)
result = max_window_product_fast(digits, 13)
print(f"Greatest product of 13 adjacent digits: {result}")
```

The benchmark over 50,000 runs:

```
Stage 2 (recompute each window):  15,764 ms
Stage 3 (sliding product):         5,929 ms
Speedup: ~2.7x
```

A meaningful improvement — and one that came entirely from two observations about how the data behaves, not from a new algorithm.

> *Real-world optimization often comes from understanding your data as much as understanding your algorithm. A 10% zero rate in the digits isn't something you'd find in a textbook — it's something you notice when you look carefully at what you're actually working with.*

------

## The Real Lesson

**Stage 1** introduces the sliding window as a pattern: a fixed-size frame that moves across a sequence one step at a time. It also introduces string slicing as a tool for extracting subsets of sequential data. Both of these appear constantly in real programming.

**Stage 2** separates data preparation from the algorithm. `digits_from_string` handles the conversion from raw text to a usable list. `max_window_product` handles the search. Neither knows about the other's job. This separation also reveals how general the sliding window pattern is — the function works on any sequence, not just this problem's data.

**Stage 3** shows that optimization can come from the data itself, not just the code. Zeros make entire windows worthless. The sliding update shortcut reduces per-step work from 13 multiplications to 1 division and 1 multiplication. Both insights came from looking carefully at what the data actually contains and how the window actually moves.

------

## Try It Yourself

**If you're just getting started:** Run Stage 1 and then manually verify the answer for a small case. Take the first 13 digits — `7316717653133` — and multiply them together. Is your result the largest possible? Try a few other 13-digit windows by hand to get a feel for how the products vary.

**Once that's comfortable:** Modify Stage 2 to find the largest product of 4 adjacent digits instead of 13. The problem statement says the answer for 4 adjacent digits is 5832. Does your modified function confirm it?

**If you want a real challenge:** The Stage 3 function has a subtle edge case in the `elif outgoing == 0` branch — it recomputes the product from scratch when recovering from a zero window. Can you trace through a small example where a zero leaves the window and verify that this recomputation produces the correct result? What would happen if we skipped the recomputation and tried to use the division shortcut instead?

------

## What's Next

Problem 10 asks for the sum of all prime numbers below two million. It's the problem where trial division — the approach we built in Problem 3 — hits a wall. The solution introduces the **Sieve of Eratosthenes**, one of the oldest known algorithms, and produces one of the most dramatic performance demonstrations in this entire series. The difference between the naive approach and the sieve is not a matter of degree. It's a different way of thinking about the problem entirely.

------

*All code in this series runs in standard Python — no installation beyond Python itself is required. If you need an IDE to get started, see the recommendations at the end of the Problem 001 article.*