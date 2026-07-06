"""
Project Euler Problem 9: Special Pythagorean Triplet
https://projecteuler.net/problem=9

There is exactly one Pythagorean triplet (a < b < c, a^2 + b^2 = c^2)
with a + b + c = 1000. Find the product a*b*c.

Answer: 31875000
"""


def triplet_product(total: int) -> int:
    """From a + b + c = total and a^2 + b^2 = c^2, solve for b in terms of a:
    b = total(total - 2a) / (2(total - a)), so only a needs to be scanned."""
    for a in range(1, total // 3):
        num = total * (total - 2 * a)
        den = 2 * (total - a)
        if num % den == 0:
            b = num // den
            c = total - a - b
            if a < b < c:
                return a * b * c
    raise ValueError("no triplet found")


if __name__ == "__main__":
    print(triplet_product(1000))
