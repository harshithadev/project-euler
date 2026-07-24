"""
Project Euler Problem 320: Factorials Divisible by a Huge Integer
https://projecteuler.net/problem=320

Compute S(1,000,000) modulo 10^18.

Answer: 278157919195482643
"""


MULTIPLIER = 1_234_567_890
MODULUS = 10 ** 18


def _smallest_prime_factors(limit: int):
    factors = [0] * (limit + 1)
    for prime in range(2, limit + 1):
        if factors[prime] == 0:
            factors[prime] = prime
            for multiple in range(prime * prime, limit + 1, prime):
                if factors[multiple] == 0:
                    factors[multiple] = prime
    return factors


def _factorial_valuation(value: int, prime: int) -> int:
    total = 0
    while value:
        value //= prime
        total += value
    return total


def _inverse_valuation(prime: int, target: int,
                       lower_bound: int) -> int:
    if _factorial_valuation(lower_bound, prime) >= target:
        return lower_bound
    lower = lower_bound
    step = prime
    upper = lower + step
    while _factorial_valuation(upper, prime) < target:
        lower = upper
        step *= 2
        upper += step
    while lower + 1 < upper:
        middle = (lower + upper) // 2
        if _factorial_valuation(middle, prime) >= target:
            upper = middle
        else:
            lower = middle
    return upper


def factorial_divisibility_sum(limit: int) -> int:
    factors = _smallest_prime_factors(limit)
    required = [0] * (limit + 1)
    witnesses = [0] * (limit + 1)
    current = total = 0
    for value in range(2, limit + 1):
        remaining = value
        while remaining > 1:
            prime = factors[remaining]
            exponent = 0
            while remaining % prime == 0:
                remaining //= prime
                exponent += 1
            required[prime] += MULTIPLIER * exponent
            if _factorial_valuation(current, prime) >= required[prime]:
                continue
            lower = max(witnesses[prime], required[prime] * (prime - 1))
            witnesses[prime] = _inverse_valuation(
                prime, required[prime], lower,
            )
            current = max(current, witnesses[prime])
        if value >= 10:
            total = (total + current) % MODULUS
    return total


if __name__ == "__main__":
    print(factorial_divisibility_sum(1_000_000))
