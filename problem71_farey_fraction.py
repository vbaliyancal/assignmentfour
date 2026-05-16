"""
problem71_farey_fraction.py
==============================================================================
Project Euler -- Problem 71
Find the numerator of the fraction immediately to the LEFT of 3/7
in the Farey sequence F(1,000,000) of reduced proper fractions.

MATHEMATICAL APPROACH  (Farey Neighbour Property)
--------------------------------------------------
In any Farey sequence, two consecutive fractions a/b and c/d satisfy:

        c*b  -  d*a  =  1          (Farey mediant / neighbour property)

We want fraction a/b immediately left of 3/7, so:

        3*b  -  7*a  =  1      with  b <= 1,000,000

Rearranging:  b = (1 + 7a) / 3

For b to be a whole number: 1 + 7a = 0 (mod 3)
  Since 7 = 1 (mod 3):   a = 2 (mod 3)

We want to MAXIMISE b (closest approach to 3/7) subject to b <= 1,000,000:

  a <= (3,000,000 - 1) / 7  <=  428,571.28...

Largest a = 2 (mod 3) satisfying this: a = 428,570
  --> b = (1 + 7 * 428,570) / 3 = 999,997

Verification: 3 * 999,997 - 7 * 428,570 = 1  (Farey condition holds)

ANSWER: 428,570
"""

from math import gcd
from typing import Tuple



# Extended Euclidean / Modular Inverse helpers

def extended_gcd(a: int, b: int) -> Tuple[int, int, int]:
    """Returns (g, x, y) such that a*x + b*y = g = gcd(a, b)."""
    if a == 0:
        return b, 0, 1
    g, x, y = extended_gcd(b % a, a)
    return g, y - (b // a) * x, x


def mod_inverse(a: int, m: int) -> int:
    """Returns a^(-1) mod m via Extended Euclidean Algorithm."""
    g, x, _ = extended_gcd(a % m, m)
    if g != 1:
        raise ValueError(f"No modular inverse: gcd({a}, {m}) = {g} != 1")
    return x % m



# Analytical Solver  -- O(1) via Farey neighbour property

def find_left_neighbour_farey(
    target_n: int,
    target_d: int,
    limit: int
) -> Tuple[int, int]:
    """
    Find the fraction immediately LEFT of target_n/target_d in F(limit).

    Uses the Farey neighbour condition:
        target_n * b - target_d * a = 1   (a/b is the left neighbour)

    Solves for the residue class of a (mod target_n), then finds the
    largest valid a -- maximises b -- gives the fraction closest to target.

    Parameters
    ----------
    target_n : Numerator of the target fraction.
    target_d : Denominator of the target fraction.
    limit    : Maximum denominator in the Farey sequence.

    Returns
    -------
    (a, b) -- numerator and denominator of the immediate left neighbour.

    Raises
    ------
    ValueError : if limit < target_d or gcd(target_n, target_d) != 1.
    """
    if limit < target_d:
        raise ValueError(f"limit {limit} must be >= target denominator {target_d}.")
    if gcd(target_n, target_d) != 1:
        raise ValueError(f"{target_n}/{target_d} is not a reduced fraction.")

    # target_d * a = target_n - 1  (mod target_n)
    # a = (target_n - 1) * inv(target_d)  (mod target_n)
    inv_d = mod_inverse(target_d, target_n)
    a_residue = ((target_n - 1) * inv_d) % target_n

    # Largest a in residue class with b = (1 + target_d*a)/target_n <= limit
    a_raw = (limit * target_n - 1) // target_d
    a = a_raw - ((a_raw - a_residue) % target_n)

    if a <= 0:
        raise ValueError("No valid reduced fraction found.")

    b = (1 + target_d * a) // target_n

    # Sanity checks (always hold by construction)
    assert target_n * b - target_d * a == 1, "Farey neighbour condition violated."
    assert b <= limit,                        "Denominator exceeds limit."
    assert a * target_d < target_n * b,       "Result not strictly less than target."
    assert gcd(a, b) == 1,                    "Result not a reduced fraction."

    return a, b


# Brute-force Solver  -- O(limit)  used only for verification

def find_left_neighbour_brute(
    target_n: int,
    target_d: int,
    limit: int
) -> Tuple[int, int]:
    """
    For each denominator d <= limit, find the largest reduced n/d < target.
    Returns the globally largest such fraction.

    Complexity: O(limit * log(limit)) -- validates the analytical solution.
    """
    best_n, best_d = 0, 1
    for d in range(1, limit + 1):
        n = (target_n * d - 1) // target_d
        if n > 0 and gcd(n, d) == 1:
            if n * best_d > best_n * d:
                best_n, best_d = n, d
    return best_n, best_d


# Display

def display_solution(
    target_n: int, target_d: int, limit: int,
    result_n: int, result_d: int
) -> None:
    sep  = "=" * 64
    dash = "-" * 64
    print("\n" + sep)
    print("  PROJECT EULER -- PROBLEM 71: Ordered Fractions")
    print(sep)
    print(f"  Target fraction    : {target_n}/{target_d}")
    print(f"  Farey sequence     : F({limit:,})")
    print(dash)
    print(f"  Left neighbour     : {result_n}/{result_d}")
    print(f"  Denominator        : {result_d:,}")
    print(f"  Farey check        : {target_n}x{result_d} - {target_d}x{result_n}"
          f" = {target_n*result_d - target_d*result_n}")
    print(f"  Reduced check      : gcd({result_n},{result_d}) = {gcd(result_n, result_d)}")
    print(f"  Value of result    : {result_n/result_d:.12f}")
    print(f"  Value of target    : {target_n/target_d:.12f}")
    print(f"  Gap                : {target_n/target_d - result_n/result_d:.2e}")
    print(dash)
    print(f"  ANSWER  -->  numerator = {result_n}")
    print(sep + "\n")



# Main

def main() -> None:
    TARGET_N = 3
    TARGET_D = 7
    LIMIT    = 1_000_000

    print("\n  -- Step 1: Verify small example (limit = 8) --")
    n, d = find_left_neighbour_farey(TARGET_N, TARGET_D, 8)
    status = "OK" if (n, d) == (2, 5) else "FAIL"
    print(f"  [{status}]  Analytical  : {n}/{d}  (expected 2/5)")

    n, d = find_left_neighbour_brute(TARGET_N, TARGET_D, 8)
    status = "OK" if (n, d) == (2, 5) else "FAIL"
    print(f"  [{status}]  Brute-force : {n}/{d}  (expected 2/5)")

    print("\n  -- Step 2: Cross-validate both methods (limit = 10,000) --")
    a_n, a_d = find_left_neighbour_farey(TARGET_N, TARGET_D, 10_000)
    b_n, b_d = find_left_neighbour_brute(TARGET_N, TARGET_D, 10_000)
    status = "OK" if (a_n, a_d) == (b_n, b_d) else "FAIL"
    print(f"  [{status}]  Analytical  : {a_n}/{a_d}")
    print(f"  [{status}]  Brute-force : {b_n}/{b_d}")

    print("\n  -- Step 3: Solve for limit = 1,000,000  (analytical, O(1)) --")
    result_n, result_d = find_left_neighbour_farey(TARGET_N, TARGET_D, LIMIT)

    display_solution(TARGET_N, TARGET_D, LIMIT, result_n, result_d)


if __name__ == "__main__":
    main()