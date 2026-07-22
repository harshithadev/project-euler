"""
Project Euler Problem 109: Darts
https://projecteuler.net/problem=109

Count distinct checkouts below 100 using at most three darts, with a double
on the final dart and order ignored only for the first two darts.

Answer: 38182
"""
from itertools import combinations_with_replacement


def checkout_count(limit: int) -> int:
    """Keep region labels distinct even when scores coincide, enumerate zero,
    one, or two unordered setup darts, and append each possible final double."""
    throws = [
        (f"{multiplier}{number}", factor * number)
        for multiplier, factor in (("S", 1), ("D", 2), ("T", 3))
        for number in range(1, 21)
    ] + [("S25", 25), ("D25", 50)]
    doubles = [(f"D{number}", 2 * number) for number in range(1, 21)] + [("D25", 50)]

    total = 0
    for _, final_score in doubles:
        total += final_score < limit
        total += sum(score + final_score < limit for _, score in throws)
        total += sum(
            first[1] + second[1] + final_score < limit
            for first, second in combinations_with_replacement(throws, 2)
        )
    return total


if __name__ == "__main__":
    print(checkout_count(100))
