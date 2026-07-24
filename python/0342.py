"""
Project Euler Problem 342: The Totient of a Square Is a Cube
https://projecteuler.net/problem=342

Sum n < 10^10 for which phi(n^2) is a perfect cube.

Answer: 5943040885644
"""

from bisect import bisect_right
from math import isqrt


def smallest_prime_factors(limit: int) -> list[int]:
    factors = list(range(limit + 1))
    factors[1] = 0
    for prime in range(2, isqrt(limit) + 1):
        if factors[prime] != prime:
            continue
        for multiple in range(
                prime * prime, limit + 1, prime):
            if factors[multiple] == multiple:
                factors[multiple] = prime
    return factors


def factor_exponents_modulo_three(
        number: int,
        factors: list[int]) -> tuple[tuple[int, int], ...]:
    result = []
    while number > 1:
        prime = factors[number]
        exponent = 0
        while number % prime == 0:
            number //= prime
            exponent += 1
        if exponent % 3:
            result.append((prime, exponent % 3))
    return tuple(result)


def totient_square_cube_sum(limit: int) -> int:
    """Enumerate prime supports while tracking phi(n^2) exponents mod 3."""
    prime_limit = isqrt(limit - 1)
    factors = smallest_prime_factors(prime_limit)
    primes = [
        value for value in range(2, prime_limit + 1)
        if factors[value] == value
    ]
    prime_indices = {
        prime: index for index, prime in enumerate(primes)
    }
    predecessor_factors = [()] * (prime_limit + 1)
    for prime in primes:
        predecessor_factors[prime] = (
            factor_exponents_modulo_three(
                prime - 1, factors
            )
        )

    residues = [0] * (prime_limit + 1)
    nonzero_residues: set[int] = set()
    selected_primes: list[int] = []
    total = 0

    def update_residue(prime: int, change: int) -> None:
        old = residues[prime]
        new = (old + change) % 3
        if old == 0 and new:
            nonzero_residues.add(prime)
        elif old and new == 0:
            nonzero_residues.remove(prime)
        residues[prime] = new

    def update_predecessor(prime: int, sign: int) -> None:
        for factor, exponent in predecessor_factors[prime]:
            update_residue(factor, sign * exponent)

    def multiplier_sum(index: int, current: int,
                       maximum: int) -> int:
        if index == len(selected_primes):
            return current
        cube = selected_primes[index] ** 3
        subtotal = 0
        value = current
        while value <= maximum:
            subtotal += multiplier_sum(
                index + 1, value, maximum
            )
            value *= cube
        return subtotal

    def add_family(base: int) -> None:
        nonlocal total
        if base > 1:
            total += base * multiplier_sum(
                0, 1, (limit - 1) // base
            )

    def include_optional(index: int, base: int) -> None:
        prime = primes[index]
        selected_primes.append(prime)
        update_predecessor(prime, 1)
        search(index - 1, base * prime * prime)
        update_predecessor(prime, -1)
        selected_primes.pop()

    def include_forced(index: int, base: int) -> None:
        prime = primes[index]
        residue = residues[prime]
        exponent = 3 if residue == 1 else 1
        new_base = base * prime ** exponent
        if new_base >= limit:
            return

        update_residue(prime, -residue)
        selected_primes.append(prime)
        update_predecessor(prime, 1)
        search(index - 1, new_base)
        update_predecessor(prime, -1)
        selected_primes.pop()
        update_residue(prime, residue)

    def search(high_index: int, base: int) -> None:
        if high_index < 0:
            if not nonzero_residues:
                add_family(base)
            return

        largest_optional = isqrt((limit - 1) // base)
        optional_end = min(
            high_index,
            bisect_right(primes, largest_optional) - 1,
        )
        if nonzero_residues:
            forced = max(nonzero_residues)
            forced_index = prime_indices[forced]
            for index in range(
                    optional_end, forced_index, -1):
                include_optional(index, base)
            include_forced(forced_index, base)
            return

        add_family(base)
        for index in range(optional_end, -1, -1):
            include_optional(index, base)

    search(len(primes) - 1, 1)
    return total


if __name__ == "__main__":
    print(totient_square_cube_sum(10 ** 10))
