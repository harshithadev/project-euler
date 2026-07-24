"""
Project Euler Problem 388: Distinct Lines
https://projecteuler.net/problem=388

Find the first and last nine digits of D(10^10).

Answer: 831907372805129931
"""

from array import array


def integer_cube_root(number: int) -> int:
    root = 1 << ((number.bit_length() + 2) // 3)
    while True:
        next_root = (2 * root + number // (root * root)) // 3
        if next_root >= root:
            while (root + 1) ** 3 <= number:
                root += 1
            while root ** 3 > number:
                root -= 1
            return root
        root = next_root


def mobius_prefix(limit: int) -> list[int]:
    mobius = array("b", [0]) * (limit + 1)
    least_prime = array("I", [0]) * (limit + 1)
    mobius[1] = 1
    primes = []
    for number in range(2, limit + 1):
        if least_prime[number] == 0:
            least_prime[number] = number
            primes.append(number)
            mobius[number] = -1
        for prime in primes:
            multiple = number * prime
            if multiple > limit:
                break
            least_prime[multiple] = prime
            if number % prime == 0:
                break
            mobius[multiple] = -mobius[number]
    prefix = [0] * (limit + 1)
    for number in range(1, limit + 1):
        prefix[number] = prefix[number - 1] + mobius[number]
    return prefix


def direction_count(number: int) -> int:
    sieve_limit = integer_cube_root(number * number)
    prefix = mobius_prefix(sieve_limit)
    cache: dict[int, int] = {}

    def mertens(value: int) -> int:
        if value <= sieve_limit:
            return prefix[value]
        if value in cache:
            return cache[value]
        result = 1
        left = 2
        while left <= value:
            quotient = value // left
            right = value // quotient
            result -= (right - left + 1) * mertens(quotient)
            left = right + 1
        cache[value] = result
        return result

    def lattice_points(quotient: int) -> int:
        return quotient * (quotient * (quotient + 3) + 3)

    mertens(number)
    total = 0
    left = 1
    while left <= sieve_limit:
        quotient = number // left
        right = min(sieve_limit, number // quotient)
        total += (
            prefix[right] - prefix[left - 1]
        ) * lattice_points(quotient)
        left = right + 1
    for quotient in range(1, number // (sieve_limit + 1) + 1):
        left = max(sieve_limit + 1, number // (quotient + 1) + 1)
        right = number // quotient
        if left <= right:
            total += (
                mertens(right) - mertens(left - 1)
            ) * lattice_points(quotient)
    return total


if __name__ == "__main__":
    assert direction_count(10 ** 6) == 831909254469114121
    answer = str(direction_count(10 ** 10))
    print(answer[:9] + answer[-9:])
