"""
Project Euler Problem 430: Range Flips
https://projecteuler.net/problem=430

Find E(10^10, 4000), rounded to two decimal places.

Answer: 5000624921.38
"""

from decimal import Decimal, ROUND_HALF_UP, getcontext


def direct_expectation(disks: int, turns: int) -> float:
    total = 0.0
    denominator = float(disks * disks)
    for index in range(1, disks + 1):
        flip_probability = 1.0 - (
            (index - 1) ** 2 + (disks - index) ** 2
        ) / denominator
        parity = 1.0 - 2.0 * flip_probability
        total += (1.0 + parity**turns) / 2.0
    return total


def large_expectation(disks: int, turns: int) -> Decimal:
    """Use the midpoint integral expansion through first order in 1/N."""
    getcontext().prec = 50
    n = Decimal(disks)
    m = Decimal(turns)
    return (
        n / 2
        + n / (2 * (2 * m + 1))
        - m * (2 * n - 1) / (2 * n * (2 * m - 1))
    )


def solve() -> str:
    value = large_expectation(10**10, 4000)
    return format(
        value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP),
        "f",
    )


if __name__ == "__main__":
    assert abs(direct_expectation(3, 1) - 10 / 9) < 1e-12
    assert abs(direct_expectation(3, 2) - 5 / 3) < 1e-12
    assert abs(direct_expectation(10, 4) - 5.157) < 0.001
    assert abs(direct_expectation(100, 10) - 51.893) < 0.001
    print(solve())
