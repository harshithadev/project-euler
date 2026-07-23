"""
Project Euler Problem 266: Pseudo Square Root
https://projecteuler.net/problem=266

Find the largest divisor no greater than the square root of the product of all
primes below 190, modulo 10^16.

Answer: 1096883702440585
"""
from bisect import bisect_right
from math import log, prod

from sympy import primerange


def subset_logs(values: list[int]) -> list[tuple[float, int]]:
    subsets = [(0.0, 0)]
    for index, value in enumerate(values):
        value_log = log(value)
        subsets += [
            (current_log + value_log, mask | (1 << index))
            for current_log, mask in subsets
        ]
    return subsets


def pseudo_square_root_prime_product(prime_limit: int) -> int:
    primes = list(primerange(2, prime_limit))
    split = len(primes) // 2
    left_primes, right_primes = primes[:split], primes[split:]
    target_log = sum(map(log, primes)) / 2

    right_subsets = subset_logs(right_primes)
    right_subsets.sort()
    right_logs = [value[0] for value in right_subsets]
    best_log = -1.0
    best_masks = (0, 0)

    for left_log, left_mask in subset_logs(left_primes):
        position = bisect_right(right_logs, target_log - left_log) - 1
        if position < 0:
            continue
        combined_log = left_log + right_subsets[position][0]
        if combined_log > best_log:
            best_log = combined_log
            best_masks = left_mask, right_subsets[position][1]

    selected = []
    for index, prime in enumerate(left_primes):
        if best_masks[0] & (1 << index):
            selected.append(prime)
    for index, prime in enumerate(right_primes):
        if best_masks[1] & (1 << index):
            selected.append(prime)
    return prod(selected)


if __name__ == "__main__":
    print(pseudo_square_root_prime_product(190) % 10 ** 16)
