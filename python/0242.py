"""
Project Euler Problem 242: Odd Triplets
https://projecteuler.net/problem=242

Count odd n and k <= n for which the number of odd-sum k-subsets of
{1, ..., n} is odd, with n <= 10^12.

Answer: 997104142249036713
"""


def binary_weight_sum(limit: int) -> int:
    """Return sum(2^popcount(value), value=0..limit)."""
    total = 0
    prefix_weight = 1
    for bit in range(limit.bit_length() - 1, -1, -1):
        if limit & (1 << bit):
            total += prefix_weight * 3 ** bit
            prefix_weight *= 2
    return total + prefix_weight


def odd_triplet_count(maximum_n: int) -> int:
    # Parity of the subset generating function shows that solutions have
    # n=4m+1 and k=4s+1 for every submask s of m.  Hence n contributes
    # 2^popcount(m) odd triplets.
    maximum_m = (maximum_n - 1) // 4
    return binary_weight_sum(maximum_m)


if __name__ == "__main__":
    print(odd_triplet_count(10 ** 12))
