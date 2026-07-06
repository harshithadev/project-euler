"""
Project Euler Problem 46: Goldbach's Other Conjecture
https://projecteuler.net/problem=46

Find the smallest odd composite that cannot be written as the sum of a
prime and twice a square.

Answer: 5777
"""
from itertools import count

from sympy import isprime


def smallest_goldbach_counterexample() -> int:
    for n in count(9, 2):
        if isprime(n):
            continue
        k = 1
        found = False
        while 2 * k * k < n:
            if isprime(n - 2 * k * k):
                found = True
                break
            k += 1
        if not found:
            return n


if __name__ == "__main__":
    print(smallest_goldbach_counterexample())
