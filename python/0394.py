"""
Project Euler Problem 394: Eating Pie
https://projecteuler.net/problem=394

Find E(40), rounded to ten decimal places.

Answer: 3.2370342194
"""

from math import log


def expected_repetitions(reciprocal_threshold: float) -> float:
    x = reciprocal_threshold
    return 7 / 9 + 2 * log(x) / 3 + 2 / (9 * x ** 3)


if __name__ == "__main__":
    assert f"{expected_repetitions(1):.10f}" == "1.0000000000"
    assert f"{expected_repetitions(2):.10f}" == "1.2676536759"
    assert f"{expected_repetitions(7.5):.10f}" == "2.1215732071"
    print(f"{expected_repetitions(40):.10f}")
