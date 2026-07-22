"""
Project Euler Problem 221: Alexandrian Integers
https://projecteuler.net/problem=221

Find the 150,000th Alexandrian integer.

Answer: 1884161251122450
"""
import heapq

from sympy import divisors


def alexandrian_integer(index: int) -> int:
    """Keep the smallest distinct values generated from divisors of p^2+1."""
    smallest = []
    selected = set()
    parameter = 1

    while len(smallest) < index or 4 * parameter ** 3 <= -smallest[0]:
        product = parameter * parameter + 1
        for divisor in divisors(product):
            if divisor * divisor > product:
                break
            other = product // divisor
            value = parameter * (parameter + divisor) * (parameter + other)
            if value in selected:
                continue
            if len(smallest) < index:
                heapq.heappush(smallest, -value)
                selected.add(value)
            elif value < -smallest[0]:
                removed = -heapq.heapreplace(smallest, -value)
                selected.remove(removed)
                selected.add(value)
        parameter += 1

    return -smallest[0]


if __name__ == "__main__":
    print(alexandrian_integer(150_000))
