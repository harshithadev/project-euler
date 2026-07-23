"""
Project Euler Problem 272: Modular Cubes, Part 2
https://projecteuler.net/problem=272

Sum n <= 10^11 having exactly 242 nontrivial cube roots of one modulo n.

Answer: 8495585919506151122
"""
from math import isqrt


def primes_through(limit: int) -> list[int]:
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for prime in range(2, isqrt(limit) + 1):
        if flags[prime]:
            flags[prime * prime::prime] = b"\x00" * (
                (limit - prime * prime) // prime + 1
            )
    return [number for number, flag in enumerate(flags) if flag]


def inert_prefix_sums(limit: int) -> tuple[list[int], list[int]]:
    primes = primes_through(limit)
    allow_one_three = bytearray(b"\x01") * (limit + 1)
    allow_one_three[0] = 0
    allow_one_three[9::9] = b"\x00" * (limit // 9)
    for prime in primes:
        if prime % 3 == 1:
            allow_one_three[prime::prime] = b"\x00" * (limit // prime)
    no_three = allow_one_three[:]
    no_three[3::3] = b"\x00" * (limit // 3)

    first, second = [0] * (limit + 1), [0] * (limit + 1)
    sum_first = sum_second = 0
    for value in range(1, limit + 1):
        if allow_one_three[value]:
            sum_first += value
        if no_three[value]:
            sum_second += value
        first[value], second[value] = sum_first, sum_second
    return first, second


def modular_cube_count_sum(limit: int) -> int:
    maximum_good_prime = limit // (9 * 7 * 13 * 19)
    good_primes = [
        prime for prime in primes_through(maximum_good_prime) if prime % 3 == 1
    ]
    inert_limit = limit // (9 * 7 * 13 * 19 * 31)
    allow_three, no_three = inert_prefix_sums(inert_limit)

    prime_count = len(good_primes)
    minimum_products = [[1] * (prime_count + 1) for _ in range(6)]
    for amount in range(1, 6):
        minimum_products[amount][prime_count] = limit + 1
    for index in range(prime_count - 1, -1, -1):
        for amount in range(1, 6):
            value = good_primes[index] * minimum_products[amount - 1][index + 1]
            minimum_products[amount][index] = min(value, limit + 1)

    def sum_good_parts(amount: int, prefix: list[int], initial: int = 1) -> int:
        total = 0

        def choose(start: int, remaining: int, product: int) -> None:
            nonlocal total
            if remaining == 1:
                maximum_power = limit // product
                for index in range(start, prime_count):
                    prime = good_primes[index]
                    if prime > maximum_power:
                        break
                    power = prime
                    while power <= maximum_power:
                        good_part = product * power
                        total += good_part * prefix[limit // good_part]
                        power *= prime
                return
            for index in range(start, prime_count - remaining + 1):
                prime = good_primes[index]
                required = minimum_products[remaining - 1][index + 1]
                if product * prime * required > limit:
                    break
                maximum_power = limit // (product * required)
                power = prime
                while power <= maximum_power:
                    choose(index + 1, remaining - 1, product * power)
                    power *= prime

        choose(0, amount, initial)
        return total

    # Five p=1 mod 3 factors, or 3^e (e>=2) plus four such factors.
    total = sum_good_parts(5, allow_three)
    power_of_three = 9
    while power_of_three * minimum_products[4][0] <= limit:
        total += sum_good_parts(4, no_three, power_of_three)
        power_of_three *= 3
    return total


if __name__ == "__main__":
    print(modular_cube_count_sum(10 ** 11))
