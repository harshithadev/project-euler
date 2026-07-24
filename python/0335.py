"""
Project Euler Problem 335: Gathering the Beans
https://projecteuler.net/problem=335

Sum M(2^k + 1) for 0 <= k <= 10^18, modulo 7^9.

Answer: 5032316
"""


MODULUS = 7 ** 9


def gathering_sum(last_exponent: int, modulus: int = MODULUS) -> int:
    """Sum the closed form M(2^k+1) = 2^(k+1) + 4^k - 3^k."""
    count = last_exponent + 1
    powers_of_two = 2 * (pow(2, count, modulus) - 1)
    powers_of_four = (
        (pow(4, count, modulus) - 1)
        * pow(3, -1, modulus)
    )
    powers_of_three = (
        (pow(3, count, modulus) - 1)
        * pow(2, -1, modulus)
    )
    return (
        powers_of_two + powers_of_four - powers_of_three
    ) % modulus


if __name__ == "__main__":
    print(gathering_sum(10 ** 18))
