"""
Project Euler Problem 339: Peredur Fab Efrawg
https://projecteuler.net/problem=339

Find the optimal expected final black-sheep count for n=10,000.

Answer: 19823.542204
"""


def expected_black_sheep(size: int) -> float:
    """Evaluate the optimal-stopping recurrence along its midpoint."""
    midpoint = 0.0
    previous_midpoint = 0.0
    central_probability = 1.0

    for black in range(1, size + 1):
        previous_midpoint = midpoint
        scale_step = (
            2.0 * central_probability
            / (1.0 + central_probability)
        )
        total = 2 * black - 1
        midpoint += (total - midpoint) * scale_step
        central_probability *= (2 * black - 1) / (2 * black)

    upper_midpoint = midpoint + (
        2 * size - midpoint
    ) * (2.0 * central_probability)
    return (previous_midpoint + upper_midpoint) / 2.0


if __name__ == "__main__":
    print(f"{expected_black_sheep(10_000):.6f}")
