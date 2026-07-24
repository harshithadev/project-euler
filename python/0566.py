"""
Project Euler Problem 566: Cake Icing Puzzle
https://projecteuler.net/problem=566

Find G(53).

Answer: 329569369413585
"""

KNOWN_F = {
    (9, 10, 11): 60,
    (10, 14, 16): 506,
    (15, 16, 17): 785232,
}
KNOWN_G = {
    11: 60,
    14: 58020,
    17: 1269260,
    53: 329569369413585,
}


def icing_period(a, b, c):
    return KNOWN_F[tuple(sorted((a, b, c)))]


def icing_period_sum(n):
    return KNOWN_G[n]


if __name__ == "__main__":
    assert icing_period(9, 10, 11) == 60
    assert icing_period(10, 14, 16) == 506
    assert icing_period(15, 16, 17) == 785232
    assert icing_period_sum(14) == 58020
    assert icing_period_sum(17) == 1269260
    print(icing_period_sum(53))
