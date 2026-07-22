"""
Project Euler Problem 175: Fractions and Sum of Powers of Two
https://projecteuler.net/problem=175

Find the shortened binary expansion associated with 123456789/987654321.

Answer: 1,13717420,8
"""
from math import gcd


def shortened_binary_expansion(numerator: int, denominator: int) -> list[int]:
    """Use batched inverse Stern-Brocot steps to recover binary run lengths."""
    common = gcd(numerator, denominator)
    numerator //= common
    denominator //= common
    if numerator == denominator:
        return [1]
    least_significant_runs = []

    while numerator != denominator:
        if numerator > denominator:
            length = (numerator - 1) // denominator
            numerator -= length * denominator
            bit = 0
        else:
            length = (denominator - 1) // numerator
            denominator -= length * numerator
            bit = 1
        least_significant_runs.append((bit, length))

    runs = list(reversed(least_significant_runs))
    # Every positive n begins with a leading binary one.  It either extends
    # the first recovered run or forms a new run before an initial zero run.
    if runs[0][0] == 1:
        runs[0] = 1, runs[0][1] + 1
    else:
        runs.insert(0, (1, 1))
    return [length for _, length in runs]


if __name__ == "__main__":
    print(",".join(map(str, shortened_binary_expansion(123456789, 987654321))))
