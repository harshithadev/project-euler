"""
Project Euler Problem 344: Silver Dollar Game
https://projecteuler.net/problem=344

Find W(1,000,000, 100) modulo 1,000,036,000,099.

Answer: 65579304332
"""

from math import comb


MODULUS = 1_000_036_000_099
PRIMES = (1_000_003, 1_000_033)


def column_ways(active: int, passive: int,
                modulus: int | None = None) -> list[int]:
    ways = [0] * (active + passive + 1)
    for active_ones in range(0, active + 1, 2):
        active_choices = comb(active, active_ones)
        for passive_ones in range(passive + 1):
            ones = active_ones + passive_ones
            ways[ones] += (
                active_choices * comb(passive, passive_ones)
            )
            if modulus is not None:
                ways[ones] %= modulus
    return ways


def fixed_bit_sum_count(total: int, ways: list[int],
                        modulus: int | None = None) -> int:
    terms = [
        (ones, count) for ones, count in enumerate(ways)
        if count
    ]
    carries = [1]
    for bit_index in range(total.bit_length()):
        target_bit = (total >> bit_index) & 1
        next_carries = [0] * (
            len(carries) + len(ways) // 2 + 2
        )
        for carry, prefix_count in enumerate(carries):
            for ones, count in terms:
                column = carry + ones
                if column % 2 != target_bit:
                    continue
                next_carry = (column - target_bit) // 2
                next_carries[next_carry] += prefix_count * count
                if modulus is not None:
                    next_carries[next_carry] %= modulus
        carries = next_carries
    return carries[0]


def losing_configurations(n: int, worthless: int,
                          modulus: int | None = None) -> int:
    coins = worthless + 1
    empty = n - coins
    active = (coins + 1) // 2
    passive = coins - active + 1
    full_ways = column_ways(active, passive, modulus)
    reduced_ways = column_ways(active - 1, passive, modulus)

    second_coin = fixed_bit_sum_count(
        empty, full_ways, modulus
    )
    other_coins = fixed_bit_sum_count(
        empty + 1, full_ways, modulus
    ) - fixed_bit_sum_count(
        empty + 1, reduced_ways, modulus
    )
    result = second_coin + (coins - 2) * other_coins
    return result if modulus is None else result % modulus


def binomial_mod_prime(n: int, k: int, prime: int) -> int:
    k = min(k, n - k)
    numerator = 1
    denominator = 1
    for offset in range(1, k + 1):
        numerator = numerator * (n - k + offset) % prime
        denominator = denominator * offset % prime
    return numerator * pow(denominator, -1, prime) % prime


def winning_configurations(n: int, worthless: int) -> int:
    coins = worthless + 1
    residues = []
    for prime in PRIMES:
        all_configurations = (
            coins * binomial_mod_prime(n, coins, prime)
        )
        residues.append((
            all_configurations
            - losing_configurations(n, worthless, prime)
        ) % prime)

    first, second = PRIMES
    multiplier = (
        (residues[1] - residues[0])
        * pow(first, -1, second)
    ) % second
    return (residues[0] + first * multiplier) % MODULUS


if __name__ == "__main__":
    print(winning_configurations(1_000_000, 100))
