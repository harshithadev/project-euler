"""
Project Euler Problem 352: Blood Tests
https://projecteuler.net/problem=352

Sum T(10000,p) for p=0.01,0.02,...,0.50.

Answer: 378563.260589
"""


def optimal_test_count(size: int, probability: float,
                       max_pool: int = 100) -> float:
    """Dynamic programming for unknown and known-positive groups."""
    max_pool = min(max_pool, size)
    healthy = 1.0 - probability
    healthy_powers = [1.0] * (max_pool + 1)
    for count in range(1, max_pool + 1):
        healthy_powers[count] = (
            healthy_powers[count - 1] * healthy
        )

    unknown = [0.0] * (size + 1)
    positive = [0.0] * (max_pool + 1)
    if size:
        unknown[1] = 1.0

    coupled_limit = min(size, max_pool)
    for count in range(2, coupled_limit + 1):
        positive_probability = 1.0 - healthy_powers[count]
        positive[count] = min(
            1.0
            + (1.0 - healthy_powers[group])
            / positive_probability
            * (positive[group] + unknown[count - group])
            + (
                1.0
                - (1.0 - healthy_powers[group])
                / positive_probability
            )
            * positive[count - group]
            for group in range(1, count)
        )
        unknown[count] = min(
            1.0
            + unknown[count - group]
            + (1.0 - healthy_powers[group]) * positive[group]
            for group in range(1, count + 1)
        )

    for count in range(coupled_limit + 1, size + 1):
        unknown[count] = min(
            1.0
            + unknown[count - group]
            + (1.0 - healthy_powers[group]) * positive[group]
            for group in range(1, max_pool + 1)
        )
    return unknown[size]


def required_sum() -> float:
    return sum(
        optimal_test_count(10_000, percent / 100)
        for percent in range(1, 51)
    )


if __name__ == "__main__":
    print(f"{required_sum():.6f}")
