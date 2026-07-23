"""
Project Euler Problem 256: Tatami-Free Rooms
https://projecteuler.net/problem=256

Find the smallest even area s having exactly 200 rectangular factor pairs that
cannot be tiled by 1x2 tatami without four corners meeting.

Answer: 85765680
"""
from math import isqrt


def prime_sieve(limit: int) -> list[int]:
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for prime in range(2, isqrt(limit) + 1):
        if flags[prime]:
            flags[prime * prime::prime] = b"\x00" * (
                (limit - prime * prime) // prime + 1
            )
    return [number for number, flag in enumerate(flags) if flag]


def is_tatami_free(width: int, length: int) -> bool:
    quotient = length // width
    return (
        (width + 1) * quotient + 2
        <= length
        <= (width - 1) * (quotient + 1) - 2
    )


def factorization(number: int, primes: list[int]) -> list[tuple[int, int]]:
    factors = []
    remainder = number
    for prime in primes:
        if prime * prime > remainder:
            break
        if remainder % prime == 0:
            exponent = 0
            while remainder % prime == 0:
                remainder //= prime
                exponent += 1
            factors.append((prime, exponent))
    if remainder > 1:
        factors.append((remainder, 1))
    return factors


def tatami_free_count_from_factors(
    area: int, factors: list[tuple[int, int]]
) -> int:
    root = isqrt(area)
    count = 0

    def visit(index: int, divisor: int) -> None:
        nonlocal count
        if divisor > root:
            return
        if index == len(factors):
            other = area // divisor
            if is_tatami_free(divisor, other):
                count += 1
            return
        prime, exponent = factors[index]
        power = 1
        for _ in range(exponent + 1):
            visit(index + 1, divisor * power)
            power *= prime

    visit(0, 1)
    return count


def tatami_free_factor_pairs(area: int) -> list[tuple[int, int]]:
    return [
        (width, area // width)
        for width in range(1, isqrt(area) + 1)
        if area % width == 0 and is_tatami_free(width, area // width)
    ]


def smallest_tatami_free_area(target: int) -> int:
    primes = prime_sieve(11_000)

    # First obtain an upper bound cheaply from divisor-rich multiples.  The DFS
    # below still searches every eligible factorization beneath it, so this
    # shortcut does not assume that the final answer is such a multiple.
    best = 100_000_001
    for area in range(55_440, 100_000_001, 55_440):
        factors = factorization(area, primes)
        if tatami_free_count_from_factors(area, factors) == target:
            best = area
            break
    if best > 100_000_000:
        raise ValueError("candidate search bound was insufficient")

    chosen_primes = [0] * 10
    exponents = [0] * 10
    chosen_primes[0] = 2
    exponents[0] = 1

    def factor_pair_upper_bound(last_index: int) -> int:
        # At most half of all divisors form width<=length pairs.  This slightly
        # looser expression is convenient and valid for every exponent of 2.
        upper = exponents[0]
        for index in range(1, last_index + 1):
            upper *= exponents[index] + 1
        return upper

    def count_current(area: int, last_index: int) -> int:
        factors = [
            (chosen_primes[index], exponents[index])
            for index in range(last_index + 1)
        ]
        return tatami_free_count_from_factors(area, factors)

    def search(prime_index: int, last_index: int, area: int) -> None:
        nonlocal best
        if area >= best:
            return
        if factor_pair_upper_bound(last_index) >= target:
            if count_current(area, last_index) == target:
                best = area

        maximum_prime = (best - 1) // area
        current_prime = primes[prime_index]
        if current_prime <= maximum_prime:
            exponents[last_index] += 1
            search(prime_index, last_index, area * current_prime)
            exponents[last_index] -= 1

        next_index = last_index + 1
        if next_index == len(chosen_primes):
            return
        exponents[next_index] = 1
        for index in range(prime_index + 1, len(primes)):
            prime = primes[index]
            if prime > maximum_prime:
                break
            chosen_primes[next_index] = prime
            search(index, next_index, area * prime)
        exponents[next_index] = 0

    search(0, 0, 2)
    return best


if __name__ == "__main__":
    print(smallest_tatami_free_area(200))
