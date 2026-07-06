"""
Project Euler Problem 12: Highly Divisible Triangular Number
https://projecteuler.net/problem=12

Find the first triangle number with over five hundred divisors.

Answer: 76576500
"""


def divisor_count(n: int) -> int:
    count = 1
    f = 2
    while f * f <= n:
        if n % f == 0:
            e = 0
            while n % f == 0:
                n //= f
                e += 1
            count *= e + 1
        f += 1
    if n > 1:
        count *= 2
    return count


def first_triangle_with_divisors(target: int) -> int:
    """T(n) = n(n+1)/2 with gcd(n, n+1) = 1, so d(T(n)) is the product of the
    divisor counts of the two coprime halves — no need to factor T(n) itself."""
    n = 1
    while True:
        if n % 2 == 0:
            d = divisor_count(n // 2) * divisor_count(n + 1)
        else:
            d = divisor_count(n) * divisor_count((n + 1) // 2)
        if d > target:
            return n * (n + 1) // 2
        n += 1


if __name__ == "__main__":
    print(first_triangle_with_divisors(500))
