"""
Project Euler Problem 97: Large Non-Mersenne Prime
https://projecteuler.net/problem=97

Find the last ten digits of 28433 * 2^7830457 + 1.

Answer: 8739992577
"""


def non_mersenne_prime_tail(digits: int) -> str:
    """Python's three-argument pow performs logarithmic-time modular
    exponentiation, so the multi-million-digit integer is never constructed."""
    modulus = 10 ** digits
    tail = (28_433 * pow(2, 7_830_457, modulus) + 1) % modulus
    return f"{tail:0{digits}d}"


if __name__ == "__main__":
    print(non_mersenne_prime_tail(10))
