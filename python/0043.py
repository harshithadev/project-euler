"""
Project Euler Problem 43: Sub-string Divisibility
https://projecteuler.net/problem=43

Find the sum of all 0-9 pandigital numbers whose consecutive 3-digit
substrings d2d3d4..d8d9d10 are divisible by 2, 3, 5, 7, 11, 13, 17.

Answer: 16695334890
"""


def substring_divisible_sum() -> int:
    """Build right-to-left: start from 3-digit multiples of 17 with distinct
    digits, then prepend one digit at a time, keeping only prefixes whose new
    3-digit window is divisible by the next prime. The candidate set stays
    tiny (< 100) instead of 10! permutations."""
    primes = (13, 11, 7, 5, 3, 2)
    candidates = [
        f"{n:03d}" for n in range(0, 1000, 17) if len(set(f"{n:03d}")) == 3
    ]
    for p in primes:
        candidates = [
            d + c
            for c in candidates
            for d in "0123456789"
            if d not in c and int((d + c)[:3]) % p == 0
        ]
    # prepend the final (leading) digit — no divisibility rule, just pandigital
    return sum(
        int(d + c)
        for c in candidates
        for d in "0123456789"
        if d not in c
    )


if __name__ == "__main__":
    print(substring_divisible_sum())
