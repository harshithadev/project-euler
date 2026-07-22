"""
Project Euler Problem 121: Disc Game Prize Fund
https://projecteuler.net/problem=121

Find the maximum whole-number prize fund that does not give the banker an
expected loss in the fifteen-turn disc game.

Answer: 2269
"""
from fractions import Fraction


def maximum_prize_fund(turns: int) -> int:
    """Dynamic programming tracks the exact probability of each blue-disc
    count; the affordable prize is the floor of the reciprocal win chance."""
    probabilities = [Fraction(1)]
    for turn in range(1, turns + 1):
        updated = [Fraction(0)] * (turn + 1)
        for blue, probability in enumerate(probabilities):
            updated[blue] += probability * Fraction(turn, turn + 1)
            updated[blue + 1] += probability * Fraction(1, turn + 1)
        probabilities = updated
    win_probability = sum(probabilities[turns // 2 + 1:])
    return win_probability.denominator // win_probability.numerator


if __name__ == "__main__":
    print(maximum_prize_fund(15))
