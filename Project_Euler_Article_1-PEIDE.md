# I Built a Python IDE to Solve 100 Math Puzzles. Then I Realized I'd Accidentally Created a CS Curriculum.

*How Project Euler, a personal obsession, and seven years of feature creep became a teaching tool I never planned to build.*

---

It started with a simple frustration. I was solving Project Euler problems — mathematical programming challenges that have occupied the obsessive minds of engineers, mathematicians, and curious tinkerers for over twenty years — and I kept losing track of things. Which problem was I on? What did the problem description say again? What answer did I get last time I ran this?

I had forty years of programming experience behind me, a background in marine electronics, and the kind of literal, data-driven thinking that makes you want to solve problems properly rather than just good enough. So I did what any self-respecting programmer does when a tool doesn't exist: I built it.

That was version 1. It was a VB6 application. It was, in retrospect, complete overkill. So I rewrote it in Python. Then I kept adding features. Seven versions and several years later, I had built something I didn't entirely expect: a tool that wasn't just for me anymore.

---

## What Is Project Euler, And Why Does It Matter?

If you haven't encountered Project Euler, it's a collection of mathematical programming problems. Problem 1: find the sum of all multiples of 3 or 5 below 1000. Problem 74: find how many numbers below one million have a digit factorial chain with exactly sixty non-repeating elements. They start accessible and get genuinely hard.

What makes them special is the combination: real mathematics (number theory, combinatorics, probability, graph theory) meets real programming. Every problem has one correct answer. There's no partial credit, no ambiguity. Either your solution produces the right number or it doesn't.

For a certain kind of brain — including mine, and including many of the students I teach — that definitiveness is deeply satisfying. It's also, I would argue, exactly the kind of problem that teaches you to actually think rather than just code.

---

## The IDE That Feature-Crept Its Way Into a Curriculum

PEIDE — the Project Euler IDE — grew feature by feature as I needed things. A panel to display the problem description so I didn't have to switch to a browser. A code editor with Python syntax highlighting. A run button that captured output and execution time. A progress grid showing which problems I'd solved.

Then a helper files tab, because I kept rewriting the same prime number sieve for every problem that needed it. Then a templates panel, because I had boilerplate I used constantly. Then a debug output panel. Then a data files tab for problems that required loading external datasets. Then code formatting with Black, linting with Pylint, a full debugger.

At some point, looking at version 7, I realized: every feature existed because a real problem demanded it. This wasn't bloat. It was the natural shape of what a programmer actually needs when working on non-trivial problems. And that, I realized, was exactly the environment I wanted students to work in.

![PEIDE v7.3 — problem description, code editor, progress grid, helper files, templates, and debug output in one environment.](Project_Euler.png)

*PEIDE v7.3 — problem description, code editor, progress grid, helper files, templates, and debug output in one environment.*

---

## Make It Work. Then Make It Better.

Here's what I've found after solving all 100 of the first Project Euler problems and tracking the execution time of every solution: the difference between a naive correct solution and an optimized correct solution is often hundreds of times faster. Problem 74 took 10.17 seconds with broken memoization. After fixing two bugs — a list where a dictionary belonged, and a cache that was being thrown away on every iteration — it ran in 0.70 seconds. Same algorithm, same logic, dramatically different performance.

Problem 73, finding fractions in a Farey sequence, took 6.85 seconds with a tree traversal approach. Replacing it with an inclusion-exclusion sieve brought it to 0.035 seconds. That's a 195x speedup. Not from a library. From thinking differently about the problem.

**This is the progression I want students to experience firsthand: make it work, then make it work better — as many times as it takes to be satisfied.**

---

## Why Build Your Own Library?

There are excellent Python libraries for almost everything you need to solve Project Euler problems. numpy, sympy, itertools — they're fast, well-tested, and freely available. So why not just use them?

Because libraries exist for two reasons: reusable code, and performance beyond native capability. You can't appreciate the second reason until you've lived through the first. A student who has written their own prime sieve, used it in ten problems, hit its performance ceiling, and then refactored it to be three times faster — that student understands why numpy exists in a way that a student who just pip-installed it never will.

Every function in a student's personal helper library should have a story. *I wrote this for problem 21. I rewrote it for problem 23 when it was too slow.* That's not just learning to code. That's learning how software actually evolves.

---

## The Four Stages

The framework I'm building toward has four stages for every problem:

**Stage 1 — Single file, native code.** Make it work. Everything in one file, no external imports. The goal is a correct answer. Performance doesn't matter yet.

**Stage 2 — Modular native code.** Make it organized. Extract reusable functions into a personal helper library. Recognize patterns across problems.

**Stage 3 — Optimized modular native code.** Make it faster. Better algorithms, memoization, sieves, precomputation. The performance data becomes the teaching tool.

**Stage 4 — External libraries.** Know your ceiling. When Stage 3 still isn't enough, reach for professional tools — but now you understand why they exist.

---

## It's About Math As Much As Code

I love both subjects equally, and Project Euler sits at their rare intersection. The solution to problem 78 — finding when the partition count of n coins first becomes divisible by one million — uses Euler's pentagonal number theorem, a piece of 18th century mathematics that Euler himself proved. The Monopoly probability problem uses Markov chains, real probability theory, not a simulation.

Students who think they don't like programming often actually don't like *trivial* programming. Project Euler filters that out immediately. The problems are genuinely interesting. The mathematics has depth. And the satisfaction of producing the correct answer — a single number that either matches or doesn't — is unlike anything a contrived classroom exercise can replicate.

---

## What Comes Next

PEIDE is open source, MIT licensed, and available on GitHub. It started as a personal tool and became something I believe has genuine educational value. I'm now working through a gold standard set of solutions for all 100 problems — Stage 1 through Stage 4 for each one — to serve as reference implementations that students can unlock after solving problems themselves.

In future posts I'll walk through specific problems — the mathematics behind them, the journey from naive to optimized solution, and what each one teaches. If you're a teacher, a self-taught programmer, a mathematician who codes, or just someone who finds these kinds of puzzles satisfying, I hope you'll follow along.

***The first hundred problems took seven years and seven versions of an IDE. The next hundred start now.***

---

## Find PEIDE

- **GitHub:** [https://github.com/CFFinch62/PEIDE](https://github.com/CFFinch62/PEIDE)
- **Project Euler:** [https://projecteuler.net](https://projecteuler.net)
- **Fragillidae Software:** [https://www.fragillidaesoftware.com](https://www.fragillidaesoftware.com)

---

*PEIDE is developed and maintained by Fragillidae Software and released under the MIT license.*
