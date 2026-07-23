"""
Project Euler Problem 235: An Arithmetic Geometric Sequence
https://projecteuler.net/problem=235

Find r such that sum((900 - 3k) r^(k - 1), k=1..5000) is -6e11.

Answer: 1.002322108633
"""


def arithmetic_geometric_sum(ratio: float, terms: int) -> float:
    total = 0.0
    power = 1.0
    for index in range(1, terms + 1):
        total += (900 - 3 * index) * power
        power *= ratio
    return total


def required_ratio(
    terms: int = 5000, target: float = -600_000_000_000.0
) -> float:
    lower, upper = 1.0, 1.01
    for _ in range(100):
        middle = (lower + upper) / 2
        if arithmetic_geometric_sum(middle, terms) > target:
            lower = middle
        else:
            upper = middle
    return (lower + upper) / 2


if __name__ == "__main__":
    print(f"{required_ratio():.12f}")
