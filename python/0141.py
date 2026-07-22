"""
Project Euler Problem 141: Square Progressive Numbers
https://projecteuler.net/problem=141

Sum progressive perfect squares below one trillion, where divisor, quotient,
and remainder are consecutive terms of a geometric progression.

Answer: 878454337159
"""
from math import gcd, isqrt


def progressive_square_sum(limit: int) -> int:
    """Coprime ratio parameters a>b and scale c give every candidate as
    n=b*c*(a^3*c+b).  Enumerate below the bound and retain exact squares."""
    squares = set()
    a = 2
    while a ** 3 + 1 < limit:
        for b in range(1, a):
            if gcd(a, b) != 1:
                continue
            c = 1
            while True:
                number = b * c * (a ** 3 * c + b)
                if number >= limit:
                    break
                root = isqrt(number)
                if root * root == number:
                    squares.add(number)
                c += 1
        a += 1
    return sum(squares)


if __name__ == "__main__":
    print(progressive_square_sum(10 ** 12))
