"""
Project Euler Problem 479: Roots on the Rise
https://projecteuler.net/problem=479

Find S(10^6) modulo 1000000007.

Answer: 191541795
"""


MODULUS = 1_000_000_007


def root_sum(limit):
    total = 0
    for value in range(2, limit + 1):
        term = (1 - value * value) % MODULUS
        geometric = (1 - pow(term, limit, MODULUS)) % MODULUS
        total += geometric * term * pow(1 - term, MODULUS - 2, MODULUS)
        total %= MODULUS
    return total


if __name__ == "__main__":
    assert root_sum(4) == 51160
    print(root_sum(10**6))
