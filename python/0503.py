"""
Project Euler Problem 503: Compromise or Persist
https://projecteuler.net/problem=503

Find F(10^6), rounded to ten decimal places.

Answer: 3.8694550145
"""


def expected_score(cards):
    normalized = 0.5
    for seen in range(cards - 1, 0, -1):
        threshold = min(seen, int(normalized * (seen + 1) + 1e-15))
        rank_sum = threshold * (threshold + 1) / 2
        normalized = (
            rank_sum / (seen + 1)
            + (seen - threshold) * normalized
        ) / seen
    return normalized * (cards + 1)


if __name__ == "__main__":
    assert abs(expected_score(3) - 5 / 3) < 1e-12
    assert abs(expected_score(4) - 15 / 8) < 1e-12
    assert abs(expected_score(10) - 2.5579365079) < 1e-10
    print(f"{expected_score(10**6):.10f}")
