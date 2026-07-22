"""
Project Euler Problem 110: Diophantine Reciprocals II
https://projecteuler.net/problem=110

Find the least n for which 1/x + 1/y = 1/n has more than four million
distinct positive-integer solutions.

Answer: 9350130049860600
"""


def least_reciprocal_solution_n(target: int) -> int:
    """Since the count is (d(n^2)+1)/2, search non-increasing prime exponent
    vectors and prune as soon as their numeric product cannot beat the best."""
    primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
    threshold = 2 * target - 1

    best = 1
    divisor_product = 1
    for prime in primes:
        best *= prime
        divisor_product *= 3
        if divisor_product > threshold:
            break

    def search(index: int, max_exponent: int, number: int, divisors: int) -> None:
        nonlocal best
        if divisors > threshold:
            best = min(best, number)
            return
        if index == len(primes):
            return
        value = number
        for exponent in range(1, max_exponent + 1):
            value *= primes[index]
            if value >= best:
                break
            search(index + 1, exponent, value, divisors * (2 * exponent + 1))

    search(0, 64, 1, 1)
    return best


if __name__ == "__main__":
    print(least_reciprocal_solution_n(4_000_000))
