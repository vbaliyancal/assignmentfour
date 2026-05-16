"""
problem_counter_puzzle.py
==============================================================================
Project Euler -- Counter Puzzle (Frog Leap / Counter Swap)

A row of 2n+1 squares has n red counters on the left and n blue on
the right, separated by one empty square. Counters may:
  - SLIDE  one square forward into an empty square
  - HOP    over one adjacent counter into an empty square beyond it

M(n) = minimum moves to fully swap all red (right) and blue (left).

DERIVING M(n)
-------------
Simulating the optimal strategy reveals a triangular pattern:

  n=1:  moves =  3  = 1*3
  n=2:  moves =  8  = 2*4
  n=3:  moves = 15  = 3*5
  n=4:  moves = 24  = 4*6

M(n) = n(n+2)      [provable by induction on the optimal swap sequence]

THE PROBLEM
-----------
Find all n where M(n) = n(n+2) is a TRIANGULAR NUMBER T_k = k(k+1)/2.

Given: first 5 values of n are 1, 3, 10, 22, 63  (sum = 99).
Find: sum of the first 40 such values of n.

REDUCING TO A PELL EQUATION
----------------------------
n(n+2) = k(k+1)/2   for some non-negative integer k
  <=>  2n(n+2) = k(k+1)
  <=>  2n^2 + 4n = k^2 + k

Substituting p = 2n+2, q = 2k+1:

  p^2 - 4 = (q^2 - 1) / 2
  <=>  q^2 - 2p^2 = -7

This is a GENERALISED PELL EQUATION:  x^2 - 2y^2 = -7
with the constraint that x = q is odd and y = p = 2n+2 is even (n >= 1).

SOLVING THE PELL EQUATION
--------------------------
New solutions from (q, p) --> (3q + 4p,  2q + 3p).

Two independent families satisfy parity constraints (q odd, p even, p >= 4):
  Family A: (5,4) --> (31,22) --> (181,128) --> ...
  Family B: (11,8) --> (65,46) --> (379,268) --> ...

Each valid solution gives:  n = (p - 2) / 2

ANSWER: 2,470,433,131,948,040
"""

from math import isqrt
from typing import Iterator



# M(n) formula

def M(n: int) -> int:
    """
    Minimum moves to swap n red and n blue counters.
    M(n) = n(n+2)  -- derived from the optimal sliding/hopping strategy.
    """
    return n * (n + 2)



# Triangle number check

def is_triangle(t: int) -> bool:
    """
    Returns True iff t is a triangular number T_k = k(k+1)/2.
    Equivalent condition: 8t + 1 is a perfect square.
    Uses integer square root -- exact, no floating point.
    """
    if t < 0:
        return False
    disc = 1 + 8 * t
    sq = isqrt(disc)
    return sq * sq == disc


# Pell equation generator -- O(1) per term, arbitrary precision

def _pell_family(q0: int, p0: int) -> Iterator[int]:
    """
    Generate all n values from one solution family of q^2 - 2p^2 = -7.

    Starting from fundamental solution (q0, p0), repeatedly applies
    the Pell recurrence:  (q, p) --> (3q + 4p,  2q + 3p).

    Yields n = (p - 2) / 2 whenever q is odd, p is even, and p >= 4.
    Yields values in strictly increasing order (p grows geometrically).
    """
    q, p = q0, p0
    while True:
        if q % 2 == 1 and p % 2 == 0 and p >= 4:
            yield (p - 2) // 2
        q, p = 3 * q + 4 * p,  2 * q + 3 * p


def generate_valid_n(count: int) -> list:
    """
    Return the first `count` positive integers n for which M(n) is triangular,
    in ascending order.

    Uses two Pell solution families merged via a min-heap for correct ordering.
    """
    import heapq

    # Two independent fundamental solutions satisfying parity constraints:
    #   Family A seed: (5, 4)  --> n=1 first
    #   Family B seed: (11, 8) --> n=3 first
    gen_a = _pell_family(5, 4)
    gen_b = _pell_family(11, 8)

    heap = []
    heapq.heappush(heap, (next(gen_a), 'A', gen_a))
    heapq.heappush(heap, (next(gen_b), 'B', gen_b))

    results = []
    while len(results) < count:
        n, family, gen = heapq.heappop(heap)
        results.append(n)
        heapq.heappush(heap, (next(gen), family, gen))

    return results


# Brute-force validator  (for small n only)

def brute_force_valid_n(count: int, search_limit: int = 10_000_000) -> list:
    """
    Scan n = 1, 2, 3, ... and collect those where M(n) is triangular.
    Practical up to search_limit ~ 10^7 (covers ~18 terms).
    Used only for cross-validation against the Pell approach.
    """
    results = []
    n = 1
    while len(results) < count and n <= search_limit:
        if is_triangle(M(n)):
            results.append(n)
        n += 1
    return results



# Display helpers

def display_solution(valid_ns: list) -> None:
    sep  = "=" * 64
    dash = "-" * 64
    print("\n" + sep)
    print("  COUNTER PUZZLE -- Values of n where M(n) is triangular")
    print(sep)
    print("  M(n) = n(n+2)    [minimum swap moves]")
    print("  T_k  = k(k+1)/2  [triangular numbers]")
    print(dash)
    print(f"  {'#':>4}   {'n':>22}   {'M(n)':>24}   {'k (T_k = M(n))'}")
    print(dash)
    for i, n in enumerate(valid_ns[:15], 1):
        mn = M(n)
        k  = (isqrt(1 + 8 * mn) - 1) // 2
        print(f"  {i:2d}.   {n:>22,}   {mn:>24,}   T({k:,})")
    if len(valid_ns) > 15:
        print(f"  ... ({len(valid_ns) - 15} more terms not shown)")
    print(dash)
    total = sum(valid_ns)
    print(f"  Number of terms : {len(valid_ns)}")
    print(f"  Sum             : {total:,}")
    print(dash)
    print(f"  ANSWER --> {total:,}")
    print(sep + "\n")



# Main

def main() -> None:
    print("\n  -- Step 1: Verify M(n) formula --")
    test_cases = [(1, 3), (2, 8), (3, 15), (4, 24)]
    for n, expected in test_cases:
        result = M(n)
        status = "OK" if result == expected else "FAIL"
        print(f"  [{status}]  M({n}) = {result}  (expected {expected})")

    print("\n  -- Step 2: Verify first 5 terms of the sequence --")
    expected_first5 = [1, 3, 10, 22, 63]
    pell_first5 = generate_valid_n(5)
    status = "OK" if pell_first5 == expected_first5 else "FAIL"
    print(f"  [{status}]  Pell method  : {pell_first5}")
    print(f"         Expected    : {expected_first5}")
    sum5 = sum(pell_first5)
    print(f"  [{'OK' if sum5 == 99 else 'FAIL'}]  Sum of first 5 = {sum5}  (expected 99)")

    print("\n  -- Step 3: Cross-validate Pell vs brute-force (first 18 terms) --")
    pell_18  = generate_valid_n(18)
    brute_18 = brute_force_valid_n(18)
    status = "OK" if pell_18 == brute_18 else "FAIL"
    print(f"  [{status}]  Both methods agree on first 18 terms")

    print("\n  -- Step 4: Compute first 40 terms (Pell, arbitrary precision) --")
    valid_40 = generate_valid_n(40)

    display_solution(valid_40)


if __name__ == "__main__":
    main()
