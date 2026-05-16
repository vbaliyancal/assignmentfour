# Coding Assignment

This repository contains solutions for two mathematical and algorithmic programming problems implemented in Python.  
Both problems focus on optimization, mathematical reasoning, and efficient computation techniques.

---

# Files Included

- `problem71_farey_fraction.py`
- `problem_counter_puzzle.py`

---

# 1. Problem 71 – Farey Fraction

## Problem Statement
Find the numerator of the fraction immediately to the left of `3/7` in the Farey sequence of order `1,000,000`.

---

## Approach Used
The solution is based on the **Farey Neighbour Property** from number theory.

Two approaches are implemented:
- Optimized mathematical solution
- Brute-force verification method

The optimized solution uses:
- Extended Euclidean Algorithm
- Modular Inverse
- Farey Sequence properties

---

## ▶ Run Command

```bash
python problem71_farey_fraction.py
```

---

# Output 1

![output](pictures/prob1.png)

---

# 2. Counter Puzzle Problem

## Problem Statement
A row contains red and blue counters separated by one empty square.  
Counters can slide or hop according to the given rules.

The task is to find values of `n` where:

\[
M(n) = n(n+2)
\]

is a triangular number, and calculate the sum of the first 40 such values.

---

## Approach Used
The problem is mathematically reduced to a **Generalized Pell Equation**.

The implementation includes:
- Pell equation recurrence relations
- Efficient sequence generation
- Brute-force validation for small cases

---

## ▶ Run Command

```bash
python problem_counter_puzzle.py
```

---

# Output 2

![output](pictures/prob2.png)