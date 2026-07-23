"""
Project Euler Problem 243: Resilience
https://projecteuler.net/problem=243

Find the smallest d for which phi(d)/(d-1) is below 15499/94744.

Answer: 892371480
"""


def primes() -> object:
    yield 2
    candidate = 3
    known = [2]
    while True:
        if all(candidate % prime for prime in known if prime * prime <= candidate):
            known.append(candidate)
            yield candidate
        candidate += 2


def smallest_denominator(target_numerator: int, target_denominator: int) -> int:
    primorial = 1
    primorial_totient = 1
    for prime in primes():
        primorial *= prime
        primorial_totient *= prime - 1
        if (
            primorial_totient * target_denominator
            < target_numerator * primorial
        ):
            multiplier = 1
            while (
                primorial_totient * multiplier * target_denominator
                >= target_numerator * (primorial * multiplier - 1)
            ):
                multiplier += 1
            return primorial * multiplier
    raise AssertionError("unreachable")


if __name__ == "__main__":
    print(smallest_denominator(15499, 94744))
