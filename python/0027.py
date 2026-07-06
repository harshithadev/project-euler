"""
Project Euler Problem 27: Quadratic Primes
https://projecteuler.net/problem=27

Considering quadratics n^2 + an + b with |a| < 1000 and |b| <= 1000, find
the product of the coefficients giving the longest run of primes for
consecutive n starting at 0.

Answer: -59231
"""


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0:
        return False
    f = 3
    while f * f <= n:
        if n % f == 0:
            return False
        f += 2
    return True


def best_quadratic_product() -> int:
    """n=0 forces b prime; n=1 forces 1 + a + b prime (so a odd when b odd,
    pruning the search hard before the inner prime-run loop)."""
    primes_b = [b for b in range(2, 1001) if is_prime(b)]
    best_len, best_product = 0, 0
    for b in primes_b:
        for a in range(-999, 1000):
            if not is_prime(1 + a + b):
                continue
            n = 2
            while is_prime(n * n + a * n + b):
                n += 1
            if n > best_len:
                best_len, best_product = n, a * b
    return best_product


if __name__ == "__main__":
    print(best_quadratic_product())
