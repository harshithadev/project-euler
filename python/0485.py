"""
Project Euler Problem 485: Maximum Number of Divisors
https://projecteuler.net/problem=485

Find S(10^8, 10^5).

Answer: 51281274340
"""

from math import isqrt

import numpy as np
from numba import njit


def primes_up_to(limit):
    flags = bytearray(b"\1") * (limit + 1)
    flags[:2] = b"\0\0"
    for prime in range(2, isqrt(limit) + 1):
        if flags[prime]:
            flags[prime * prime : limit + 1 : prime] = b"\0" * (
                (limit - prime * prime) // prime + 1
            )
    return np.array(
        [value for value in range(2, limit + 1) if flags[value]],
        dtype=np.int32,
    )


@njit(cache=True)
def maximum_divisor_sum(limit, window, primes, block_size=1_000_000):
    capacity = window + 1
    queue_indices = np.empty(capacity, dtype=np.int64)
    queue_values = np.empty(capacity, dtype=np.int32)
    head = tail = count = 0
    total = 0

    for block_start in range(1, limit + 1, block_size):
        block_end = min(limit, block_start + block_size - 1)
        length = block_end - block_start + 1
        remaining = np.arange(
            block_start, block_end + 1, dtype=np.int64
        )
        divisors = np.ones(length, dtype=np.int32)
        for prime in primes:
            if prime * prime > block_end:
                break
            first = ((block_start + prime - 1) // prime) * prime
            for multiple in range(first, block_end + 1, prime):
                offset = multiple - block_start
                exponent = 0
                while remaining[offset] % prime == 0:
                    remaining[offset] //= prime
                    exponent += 1
                divisors[offset] *= exponent + 1
        for offset in range(length):
            if remaining[offset] > 1:
                divisors[offset] *= 2
            number = block_start + offset
            value = divisors[offset]
            while count:
                previous = (tail - 1) % capacity
                if queue_values[previous] > value:
                    break
                tail = previous
                count -= 1
            queue_indices[tail] = number
            queue_values[tail] = value
            tail = (tail + 1) % capacity
            count += 1
            while count and queue_indices[head] <= number - window:
                head = (head + 1) % capacity
                count -= 1
            if number >= window:
                total += queue_values[head]
    return total


def divisor_window_sum(limit, window):
    return maximum_divisor_sum(limit, window, primes_up_to(isqrt(limit)))


if __name__ == "__main__":
    assert divisor_window_sum(1000, 10) == 17176
    print(divisor_window_sum(10**8, 10**5))
