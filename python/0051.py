"""
Project Euler Problem 51: Prime Digit Replacements
https://projecteuler.net/problem=51

Find the smallest prime which, by replacing a set of identical digits with
each digit 0-9, yields an eight-prime family.

Answer: 121313
"""
from itertools import combinations

from sympy import isprime, primerange


def smallest_eight_family_prime() -> int:
    """An 8-family needs the replaced positions to be a multiple of 3 in
    count (digit-sum mod 3 argument), and for 6-digit primes replacing 3
    identical digits suffices. Scan primes in order so the first hit wins."""
    for p in primerange(10, 1_000_000):
        s = str(p)
        for digit in "012":  # replaced digit must be < 3 to allow 8 survivors
            if s.count(digit) < 3:
                continue
            positions = [i for i, c in enumerate(s) if c == digit]
            for combo in combinations(positions, 3):
                family = 0
                smallest = None
                for d in "0123456789":
                    if combo[0] == 0 and d == "0":
                        continue
                    candidate = list(s)
                    for i in combo:
                        candidate[i] = d
                    value = int("".join(candidate))
                    if isprime(value):
                        family += 1
                        if smallest is None:
                            smallest = value
                if family == 8:
                    return smallest
    raise RuntimeError("not found")


if __name__ == "__main__":
    print(smallest_eight_family_prime())
