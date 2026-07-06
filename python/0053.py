"""
Project Euler Problem 53: Combinatoric Selections
https://projecteuler.net/problem=53

How many values of C(n, r) for 1 <= n <= 100 exceed one million?

Answer: 4075
"""
from math import comb


def selections_over(threshold: int, max_n: int) -> int:
    count = 0
    for n in range(1, max_n + 1):
        for r in range(n // 2 + 1):
            if comb(n, r) > threshold:
                # symmetric row: everything between r and n-r also exceeds
                count += n - 2 * r + 1
                break
    return count


if __name__ == "__main__":
    print(selections_over(1_000_000, 100))
