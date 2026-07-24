"""
Project Euler Problem 498: Remainder of Polynomial Division
https://projecteuler.net/problem=498

Find C(10^13,10^12,10^4) modulo 999999937.

Answer: 472294837
"""

from math import comb


MODULUS = 999_999_937


def coefficient(n, m, degree):
    return comb(n, degree) * comb(n - degree - 1, m - degree - 1)


def binomial_mod_prime(n, k, prime, factorial, inverse_factorial):
    result = 1
    while n or k:
        n_digit, k_digit = n % prime, k % prime
        if k_digit > n_digit:
            return 0
        result *= factorial[n_digit]
        result *= inverse_factorial[k_digit]
        result *= inverse_factorial[n_digit - k_digit]
        result %= prime
        n //= prime
        k //= prime
    return result


def target_coefficient(n, m, degree):
    pairs = ((n, degree), (n - degree - 1, m - degree - 1))
    maximum_digit = max(
        value % MODULUS for pair in pairs for value in pair
    )
    factorial = [1] * (maximum_digit + 1)
    for value in range(1, maximum_digit + 1):
        factorial[value] = factorial[value - 1] * value % MODULUS
    inverse_factorial = [1] * (maximum_digit + 1)
    inverse_factorial[-1] = pow(
        factorial[-1], MODULUS - 2, MODULUS
    )
    for value in range(maximum_digit, 0, -1):
        inverse_factorial[value - 1] = (
            inverse_factorial[value] * value % MODULUS
        )
    return (
        binomial_mod_prime(
            n, degree, MODULUS, factorial, inverse_factorial
        )
        * binomial_mod_prime(
            n - degree - 1,
            m - degree - 1,
            MODULUS,
            factorial,
            inverse_factorial,
        )
        % MODULUS
    )


if __name__ == "__main__":
    assert coefficient(6, 3, 1) == 24
    assert coefficient(100, 10, 4) == 227197811615775
    print(target_coefficient(10**13, 10**12, 10**4))
