# Problem Solving with Code
### A Project Euler Teaching Series

A complete set of articles and Python code from the *Problem Solving with Code* series, originally published on Substack. The series uses [Project Euler](https://projecteuler.net) problems as a vehicle for teaching programming, mathematics, and algorithmic thinking — simultaneously, the way they actually belong together.

---

## About the Series

Project Euler is a collection of mathematical programming challenges. Every problem has exactly one correct answer. That definitiveness is the point: there is no partial credit, no ambiguity, and no way to pretend you understood something you didn't.

This series works through a curated set of those problems, with each article covering the full journey from a naive first attempt to a well-structured, optimized solution. The teaching target is someone who is learning to code, or who can already code but wants to learn to think algorithmically. The emphasis throughout is on *why* — why this algorithm, why this data structure, why this approach rather than that one.

The series also documents [PEIDE](https://github.com/CFFinch62/PEIDE), a purpose-built Python IDE for Project Euler that grew over seven versions into a genuine teaching environment.

---

## The Four-Stage Framework

Every problem in the series is solved in up to four stages:

| Stage | Name | Goal |
|-------|------|------|
| **1** | Single file, native code | Make it work. One correct answer, no imports. |
| **2** | Modular native code | Make it organized. Extract reusable functions into a shared library. |
| **3** | Optimized modular native code | Make it faster. Better algorithms, memoization, sieves, precomputation. |
| **4** | External libraries | Know your ceiling. Reach for professional tools — but understand why they exist. |

---

## Articles

| # | File | Problem | Key Concept |
|---|------|---------|-------------|
| 1 | [Project_Euler_Article_1-PEIDE.md](Project_Euler_Article_1-PEIDE.md) | Introduction | PEIDE, the four-stage framework, building a personal library |
| 2 | [Project_Euler_Article_2-p001_Multiples.md](Project_Euler_Article_2-p001_Multiples.md) | P001 — Multiples of 3 or 5 | Loops vs. closed-form formulas; when each is appropriate |
| 3 | [Project_Euler_Article_3-p002_Fibanacci.md](Project_Euler_Article_3-p002_Fibanacci.md) | P002 — Even Fibonacci Numbers | Generating sequences vs. filtering them; recognizing hidden patterns |
| 4 | [Project_Euler_Article_4-p003_Prime_Factors.md](Project_Euler_Article_4-p003_Prime_Factors.md) | P003 — Largest Prime Factor | Prime factorization; the structure of prime numbers |
| 5 | [Project_Euler_Article_5-p004_Search_Direction.md](Project_Euler_Article_5-p004_Search_Direction.md) | P004 — Largest Palindrome Product | Search direction; early termination as a design decision |
| 6 | [Project_Euler_Article_6-p008_Sliding_Window.md](Project_Euler_Article_6-p008_Sliding_Window.md) | P008 — Largest Product in a Series | The sliding window pattern |
| 7 | [Project_Euler_Article_7-p010.md](Project_Euler_Article_7-p010.md) | P010 — Summation of Primes | The Sieve of Eratosthenes; when the naive approach hits a wall |
| 8 | [Project_Euler_Article_8-p014.md](Project_Euler_Article_8-p014.md) | P014 — Longest Collatz Sequence | Memoization; never compute the same thing twice |
| 9 | [Project_Euler_Article_9-p015.md](Project_Euler_Article_9-p015.md) | P015 — Lattice Paths | Recursion, memoization, and combinatorics as three views of one structure |
| 10 | [Project_Euler_Article_10-p018_067.md](Project_Euler_Article_10-p018_067.md) | P018 & P067 — Maximum Path Sum | Dynamic programming; problems that cannot be brute-forced |
| 11 | [Project_Euler_Article_11-p022.md](Project_Euler_Article_11-p022.md) | P022 — Names Scores | Data pipelines; knowing when to stop optimizing |
| 12 | [Project_Euler_Article_12-p031.md](Project_Euler_Article_12-p031.md) | P031 — Coin Sums | Top-down vs. bottom-up dynamic programming |
| 13 | [Project_Euler_Article_13-p081_083.md](Project_Euler_Article_13-p081_083.md) | P081 & P083 — Path Sum in a Matrix | When a constraint change breaks DP's ordering; Dijkstra's algorithm |

Two additional reference documents accompany the series:

- [Project_Euler_Series_Principles.md](Project_Euler_Series_Principles.md) — A reference guide collecting the Python, mathematics, CS, and problem-solving concepts covered across the series.
- [Project_Euler_Series_Wrapup.md](Project_Euler_Series_Wrapup.md) — Series conclusion: what the problems actually taught, beyond the code.

---

## Code Files

All code is in the `Code Files/` directory. Each file follows the four-stage structure within comments, so the progression from naive to optimized is visible in a single file.

| File | Problem(s) |
|------|-----------|
| `p001_stage1.py` | P001 — Stage 1 only (single file baseline) |
| `p001_stage2.py` | P001 — Stage 2 (modular) |
| `p001_stage3.py` | P001 — Stage 3 (optimized) |
| `p002_all_stages.py` | P002 — Fibonacci (all stages) |
| `p003_all_stages.py` | P003 — Prime factors (all stages) |
| `p004_all_stages.py` | P004 — Palindrome product (all stages) |
| `p008_all_stages.py` | P008 — Sliding window (all stages) |
| `p010_all_stages.py` | P010 — Prime sieve (all stages) |
| `p014_all_stages.py` | P014 — Collatz / memoization (all stages) |
| `p015_all_stages.py` | P015 — Lattice paths (all stages) |
| `p018_067_all_stages.py` | P018 & P067 — Dynamic programming triangles (all stages) |
| `p022_all_stages.py` | P022 — Names scores (all stages) |
| `p031_all_stages.py` | P031 — Coin sums (all stages) |
| `p081_083_all_stages.py` | P081 & P083 — Matrix path sums / Dijkstra (all stages) |
| `pe_series_library.py` | Shared helper library built across the series |

---

## Requirements

Python 3.8 or later. All Stage 1–3 solutions use only the Python standard library. Stage 4 solutions may use `numpy` or `sympy` where noted in the article.

---

## Related Links

- **Substack series**: [chuckfinch.substack.com](https://chuckfinch.substack.com/)
- **PEIDE** (Project Euler IDE, open source): [github.com/CFFinch62/PEIDE](https://github.com/CFFinch62/PEIDE)
- **Project Euler**: [projecteuler.net](https://projecteuler.net)
- **Fragillidae Software**: [fragillidaesoftware.com](https://www.fragillidaesoftware.com)

---

## License

This material is free for personal use. It may not be used for commercial purposes or personal financial gain without explicit written permission from the author. To request permission, contact the author through [chuckfinch.substack.com](https://chuckfinch.substack.com/).
