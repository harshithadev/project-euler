"""
Project Euler Problem 78: Coin Partitions
https://projecteuler.net/problem=78

Find the least n for which the partition number p(n) is divisible by one
million.

Answer: 55374
"""


def first_divisible_partition(modulus: int) -> int:
    """Euler's pentagonal number theorem gives the O(n sqrt(n)) recurrence
    p(n) = sum (-1)^(k+1) [p(n - k(3k-1)/2) + p(n - k(3k+1)/2)], computed
    mod 10^6 so the bignums never grow."""
    p = [1]
    n = 0
    while True:
        n += 1
        total = 0
        k = 1
        while True:
            g1 = k * (3 * k - 1) // 2
            if g1 > n:
                break
            sign = 1 if k % 2 else -1
            total += sign * p[n - g1]
            g2 = k * (3 * k + 1) // 2
            if g2 <= n:
                total += sign * p[n - g2]
            k += 1
        total %= modulus
        if total == 0:
            return n
        p.append(total)


if __name__ == "__main__":
    print(first_divisible_partition(1_000_000))
