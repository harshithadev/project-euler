"""
Project Euler Problem 202: Laserbeam
https://projecteuler.net/problem=202

Count the paths that return to the entry vertex after 12,017,639,147 bounces.

Answer: 1209002624
"""


def distinct_prime_factors(number: int) -> list[int]:
    factors = []
    candidate = 2
    while candidate * candidate <= number:
        if number % candidate == 0:
            factors.append(candidate)
            while number % candidate == 0:
                number //= candidate
        candidate += 1 if candidate == 2 else 2
    if number > 1:
        factors.append(number)
    return factors


def laser_paths(bounces: int) -> int:
    """Count admissible coprime directions in the unfolded triangle tiling."""
    span = (bounces + 3) // 2
    # The congruence already excludes multiples of three.
    prime_factors = [prime for prime in distinct_prime_factors(span) if prime != 3]
    total = 0

    # A valid direction is x == 2 (mod 3), 1 <= x < span, gcd(x, span) = 1.
    for mask in range(1 << len(prime_factors)):
        divisor = 1
        sign = 1
        for index, prime in enumerate(prime_factors):
            if mask & (1 << index):
                divisor *= prime
                sign = -sign

        quotient_limit = (span - 1) // divisor
        residue = 2 * pow(divisor, -1, 3) % 3
        count = (
            (quotient_limit - residue) // 3 + 1
            if quotient_limit >= residue
            else 0
        )
        total += sign * count

    return total


if __name__ == "__main__":
    print(laser_paths(12_017_639_147))
