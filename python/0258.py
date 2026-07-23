"""
Project Euler Problem 258: A Lagged Fibonacci Sequence
https://projecteuler.net/problem=258

Find g(10^18) modulo 20092010 for the stated order-2000 recurrence.

Answer: 12747994
"""
import numpy as np


def polynomial_product(
    left: np.ndarray, right: np.ndarray, modulus: int
) -> np.ndarray:
    order = len(left)
    product = np.convolve(left, right).astype(np.int64, copy=False)
    high = product[order:]
    result = product[:order].copy()
    # The characteristic relation is x^order = x+1.  The product degree is
    # below 2*order, so a single vectorized fold suffices.
    result[:-1] += high
    result[1:] += high
    result %= modulus
    return result


def lagged_fibonacci(index: int, order: int = 2000, modulus: int = 20_092_010) -> int:
    if index < order:
        return 1
    result = np.zeros(order, dtype=np.int64)
    result[0] = 1
    power = np.zeros(order, dtype=np.int64)
    power[1] = 1
    exponent = index
    while exponent:
        if exponent & 1:
            result = polynomial_product(result, power, modulus)
        exponent //= 2
        if exponent:
            power = polynomial_product(power, power, modulus)
    return int(result.sum() % modulus)


if __name__ == "__main__":
    print(lagged_fibonacci(10 ** 18))
