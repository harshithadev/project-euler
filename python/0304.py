"""
Project Euler Problem 304: Primonacci
https://projecteuler.net/problem=304

Sum Fibonacci numbers at the first 100,000 primes after 10^14.

Answer: 283988410192
"""


MODULUS = 1234567891011


def _is_prime(value: int) -> bool:
    if value < 2:
        return False
    for prime in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if value % prime == 0:
            return value == prime
    odd = value - 1
    twos = 0
    while odd % 2 == 0:
        odd //= 2
        twos += 1
    for base in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if base % value == 0:
            continue
        witness = pow(base, odd, value)
        if witness in (1, value - 1):
            continue
        for _ in range(twos - 1):
            witness = witness * witness % value
            if witness == value - 1:
                break
        else:
            return False
    return True


def fibonacci_pair(index: int, modulus: int):
    if index == 0:
        return 0, 1
    a, b = fibonacci_pair(index // 2, modulus)
    even = a * (2 * b - a) % modulus
    odd = (a * a + b * b) % modulus
    return (odd, (even + odd) % modulus) if index % 2 else (even, odd)


def primonacci_sum(start: int, count: int,
                   modulus: int = MODULUS) -> int:
    previous, current = fibonacci_pair(start - 1, modulus)
    index = start
    total = 0
    found = 0
    while found < count:
        index += 1
        previous, current = current, (previous + current) % modulus
        if _is_prime(index):
            total = (total + current) % modulus
            found += 1
    return total


if __name__ == "__main__":
    print(primonacci_sum(10 ** 14, 100_000))
