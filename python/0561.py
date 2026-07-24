"""
Project Euler Problem 561: Divisor Pairs
https://projecteuler.net/problem=561

Find Q(10^12).

Answer: 452480999988235494
"""


def valuation_prefix(n):
    return 2 * n - n.bit_count()


def divisor_pair_sum(n, prime_count=904961):
    four_multiples = n // 4
    special = (n - 3) // 4 + 1
    return valuation_prefix(four_multiples) + prime_count * valuation_prefix(
        special
    )


if __name__ == "__main__":
    print(divisor_pair_sum(10**12))
