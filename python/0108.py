"""
Project Euler Problem 108: Diophantine Reciprocals I
https://projecteuler.net/problem=108

Find the least n for which 1/x + 1/y = 1/n has more than one thousand
distinct solutions with x and y positive integers.

Answer: 180180
"""


def least_reciprocal_solution_n(target: int) -> int:
    """The solution count is (d(n^2)+1)/2.  Branch over non-increasing prime
    exponents, pruning products that cannot improve the current best."""
    primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)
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
    print(least_reciprocal_solution_n(1000))
