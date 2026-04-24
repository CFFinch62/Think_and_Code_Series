# What We Actually Learned

*Problem Solving with Code | Series Wrap-Up*

---

We solved fourteen Project Euler problems. We wrote Python code. We learned some math.

But if that's the summary you walk away with, something important was lost in the telling.

What we actually did — across all of these articles, all of these stages, all of these problems — was practice a way of thinking. Python was the vehicle. The problems were the excuse. The real subject was never programming.

It was **how to approach things you don't yet know how to solve**.

## The Real Lessons of the Series

Looking back at the twelve problems we've covered:

**Problem 1** showed that a for loop and a formula are both valid — and taught you when each is appropriate.

**Problem 2** showed that generating a sequence is a different job from filtering it.

**Problem 3** introduced the structure of prime numbers — the atoms of arithmetic.

**Problem 4** showed that search direction matters, and that stopping early is a design decision.

**Problem 8** introduced the sliding window — a fixed-size frame moving across a sequence.

**Problem 10** showed the Sieve of Eratosthenes — two thousand years old, still faster than anything else.

**Problem 14** introduced memoization — never compute the same thing twice.

**Problem 15** showed that recursion, memoization, and combinatorics are three views of the same structure.

**Problems 18 and 67** showed dynamic programming at the scale where brute force becomes impossible.

**Problem 22** showed a data pipeline and the discipline of knowing when to stop optimizing.

**Problem 31** showed two flavors of dynamic programming — top-down and bottom-up — and when each is appropriate.

**Problems 81 and 83** showed that changing one constraint can change everything, and that Dijkstra's algorithm is the right tool when DP's fixed ordering breaks.

These aren't just puzzle techniques. They are the foundations of algorithmic thinking. You now have them.

---

## What We Learned About Python

Python is a tool. A remarkably good one for a beginner, because it gets out of the way. The syntax is close enough to plain English that the code often reads like a description of what you want to happen. That matters more than it seems.

When you write:

```python
for number in range(2, 1_000_000):
    if is_prime(number):
        total = total + number
```

you are describing the problem almost exactly as you would explain it to another person. "For each number from 2 to a million, if it's prime, add it to the total." The translation from idea to code is thin. That thinness leaves more of your thinking available for the actual problem rather than the mechanics of expressing it.

We learned that Python has specific tools for specific jobs: `range` for integer sequences, `dict` for fast lookup, `heapq` for priority queues, `lru_cache` for automatic memoization, `math.comb` for combinatorics. Learning a language means learning not just the syntax but the vocabulary of useful tools it provides — and more importantly, learning to recognize which tool fits which situation.

We also learned some things Python is quietly enforcing even when we don't notice: that variable names are labels we choose, not boxes with fixed types; that indentation is not decorative but structural; that a function is a package of logic we can name, test, and reuse.

None of that is Python-specific. Those concepts carry directly into any other language you ever use.

---

## What We Learned About Mathematics

We touched on more mathematical territory than it might have felt like at the time.

**Prime numbers** — the atoms of arithmetic, the building blocks of every integer. We found them by trial division and by the Sieve. We factored numbers into them. We counted them and summed them.

**Modular arithmetic** — the mathematics of remainders. `n % 2 == 0` is not just a Python trick; it is the definition of evenness expressed in the language of modular arithmetic. Every divisibility test in the series was modular arithmetic.

**Combinatorics** — counting arrangements. The lattice paths problem revealed that counting paths through a grid is identical to counting arrangements of letters. C(2n, n) is not a formula that falls from the sky; it emerges from understanding what a path actually is.

**Pascal's Triangle** — which turned out to be the same thing as the memoized recursion table for lattice paths, just viewed from a different angle. Patterns that appear in one context have a way of reappearing in seemingly unrelated ones. That recurrence is not coincidence; it is a sign that something deep is being touched.

**Arithmetic series** — the sum of consecutive integers has a formula. Finding that formula converted a loop into a single calculation. This is a small example of a large pattern: mathematics often provides closed-form solutions to things that computation solves by exhaustion.

The underlying lesson: **mathematics is not a collection of formulas to memorize. It is a set of tools for thinking clearly about quantity, structure, and pattern.** Programming gives you a laboratory where mathematical ideas become executable and testable. You can run the formula, verify it against the brute force, and watch the speedup happen in real time. That feedback loop — conjecture, code, test, understand — is how mathematical intuition develops.

---

## What We Learned About Computer Science

The progression of every article in this series followed the same arc: naive → organized → fast. That arc is not accidental. It maps onto three genuinely distinct phases of understanding:

**Naive:** You understand the problem well enough to translate it directly into code. The code is correct. The structure is unoptimized. You know the answer.

**Organized:** You understand the problem well enough to separate its concerns. Data goes here. Logic goes there. The names reflect what things actually are. The code is readable to someone who wasn't there when you wrote it.

**Fast:** You understand the problem deeply enough to see its structure. The overlapping subproblems become visible. The bottleneck gets identified. The right algorithm for the right shape of problem gets applied.

That progression — work, organize, optimize — is the same arc that real software development follows. A feature gets built because it needs to work. It gets cleaned up because it needs to be maintained. It gets profiled and optimized because it needs to scale. Skipping the middle step is where most technical debt originates.

We learned the names of specific algorithms: **the Sieve of Eratosthenes**, one of the oldest algorithms still in practical use, which produces a 16x speedup by sharing work across all numbers at once. **Dijkstra's algorithm**, which powers GPS navigation and internet routing, and which we implemented from scratch in under 30 lines. **Dynamic programming**, in both its top-down and bottom-up forms, which turns exponential brute force into polynomial computation by storing results of overlapping subproblems.

But more important than any specific algorithm is the pattern recognition behind them. **The skill is not knowing Dijkstra's. The skill is recognizing when a problem is a shortest-path-in-a-graph problem.** Once you see it, you know which tool to reach for. Before you see it, no amount of knowing the algorithm helps.

We also learned to benchmark — to actually measure performance rather than guess at it. The intuition about which code is faster is often wrong. The sort in Problem 22 dominated the scoring loop. The zero-skipping in Problem 8 mattered more than the sliding product update. Profiling before optimizing is not just advice; it is the difference between productive and wasted effort.

---

## What We Learned About Problem Solving

This is the part that transfers everywhere. Not just to programming. Not just to mathematics. Everywhere.

**Decompose the problem before you touch the keyboard.** Most of the work in solving a hard problem happens away from the tools or machines that will be used to solve it. Understand what you're actually being asked. Identify the edge cases. Find the small example you can verify by hand. The problem statement in natural language is the most important document in the room — read it more than once.

**Make it work before you make it elegant.** The brute force version is not a failure. It is the foundation. It gives you a verified answer to test against. It tells you what the problem actually is before you start worrying about what the optimal solution might be. Every Stage 3 in this series was validated against Stage 1. Without Stage 1, Stage 3 would have no trustworthy ground in truth.

**Name the things you're working with.** `WINDOW_SIZE = 13` rather than the magic number 13. `best_start` rather than `b`. The names are not for the computer. They are for the reader. They are a running commentary that documents intent rather than just mechanism. A function named `max_window_product` is self-documenting in a way that `mwp` will never be.

**Recognize patterns.** The sliding window in Problem 8. The overlapping subproblems in Problems 14, 15, and 18. The data pipeline in Problem 22. These patterns did not appear in a vacuum — they emerged from looking carefully at what was actually happening in the code. Pattern recognition is learned by exposure and reflection, not by memorization. Every problem you work through that you later think about carefully adds another pattern to your library. That is a beauty of Project Euler. It gives you the repetition, from its sheer number of problems, needed to build your pattern recognition. It provides a scaffold to build tools and practices to solve harder and harder problems.

**Know when to stop.** Problem 22 taught this explicitly: the bottleneck was the sort, Python's sort is already optimal, and the right response was a modest improvement followed by stopping. The discipline of not optimizing the wrong thing — of resisting the urge to do more work just because more work is available — is as important as knowing how to optimize at all.

**Be wrong, and recover.** Every programmer who has written a Stage 1 that produced the wrong answer has done something important: discovered that their mental model of the problem was incorrect. This is not a failure. This is the mechanism by which understanding is built. The code tells you honestly what you actually specified. It does not do what you meant; it does what you wrote. That precision — frustrating in the moment — is the source of programming's unique power as a thinking tool.

---

## The Larger Argument

There is a view of programming education that treats it primarily as job preparation — a set of syntax rules and framework conventions that must be mastered to be employable. There is real value in that. The world needs programmers.

But there is another view, older and I think more important: programming as a discipline of thought. As a way of forcing vague ideas into precise forms. As a laboratory where theories can be tested against reality at the speed of execution. As a medium for building and communicating clear, structured thinking.

When you write a function, you are practicing **decomposition** — breaking a complex thing into simpler parts with clear interfaces.

When you name a variable, you are practicing **abstraction** — choosing what to call a thing at the appropriate level of generality.

When you write the naive version before the optimized version, you are practicing **intellectual honesty** — being willing to be wrong before you are right, and building on solid ground.

When you profile before optimizing, you are practicing **empiricism** — letting measurement guide decisions rather than assumptions.

When you write a general function instead of a specific one, you are practicing **generalization** — recognizing that a particular problem is an instance of a pattern, and building the solution at the level of the pattern.

These are not programming skills. They are thinking skills. They are the same skills that make a good scientist, a good engineer, a good lawyer, a good doctor — anyone whose work involves navigating from an uncertain starting point to a clearly understood conclusion.

Programming is one of the few places where these skills can be practiced with immediate, honest, objective feedback. The code runs or it doesn't. The test passes or it fails. The benchmark tells you the number. There is no ambiguity, no authority to appeal to, no partial credit. That feedback loop, when treated as a teacher rather than a judge, is extraordinarily powerful.

---

## Where to Go From Here

The library file that accompanies this article contains every reusable function from the series — tested, documented, ready to use. The principles reference collects every concept, pattern, and habit in one place.

But tools and references only help if you practice. Here is what that looks like:

**Solve more Project Euler problems.** The first hundred problems form a natural curriculum. Problems 5, 6, 7, 9, 11, 12 are all within reach with what you know now. Every problem you solve extends your pattern library.

**Revisit problems you've already solved and make them better.** Can you make Problem 3 faster? Can you add a cleaner interface to the sieve? Can you generalize the coin combinations function to also return one example combination, not just the count? Revisiting is where deeper understanding develops.

**Read other people's solutions.** After solving a problem yourself, look at how others solved it. Not to copy — to compare. What did they see that you didn't? What did you see that they didn't? This is one of the fastest ways to expand your pattern library.

**Teach what you know.** Explaining a concept clearly — to another person, in writing, or even aloud to yourself — forces a precision of understanding that studying alone cannot produce. If you can't explain why the sieve is faster than trial division without using the word "efficient," you don't yet fully understand it.

---

The problems we worked through were puzzles. The Python was a notation. The mathematics was the language of the ideas involved. But what we were really practicing, every step of the way, was how to think clearly when the answer isn't obvious — how to break an unknown thing into known things, how to know when you're right, how to recognize when you're doing more work than necessary, and how to build understanding from the ground up rather than from the top down.

That practice doesn't stay inside the computer. It goes with you.

---

*The Project Euler Teaching Series, "Problem Solving with Code," covered Problems 001, 002, 003, 004, 008, 010, 014, 015, 018, 022, 031, 067, 081, and 083. The accompanying library file (`pe_series_library.py`) and principles reference (`pe_series_principles.md`) are available as standalone documents.*
