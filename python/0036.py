"""
Project Euler Problem 36: Double-base Palindromes
https://projecteuler.net/problem=36

Find the sum of all numbers below one million that are palindromic in both
base 10 and base 2.

Answer: 872187
"""


def double_base_palindrome_sum(limit: int) -> int:
    """Generate decimal palindromes directly from their halves (about 2000
    of them below a million) instead of testing every number."""
    total = 0
    for half in range(1, 1000):
        s = str(half)
        for pal in (int(s + s[::-1]), int(s + s[:-1][::-1])):  # even/odd length
            if pal < limit:
                b = bin(pal)[2:]
                if b == b[::-1]:
                    total += pal
    return total


if __name__ == "__main__":
    print(double_base_palindrome_sum(1_000_000))
