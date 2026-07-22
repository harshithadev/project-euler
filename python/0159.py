"""
Project Euler Problem 159: Digital Root Sums of Factorisations
https://projecteuler.net/problem=159

Sum mdrs(n) for 2 <= n < 1,000,000.

Answer: 14489159
"""


def maximum_digital_root_sum(limit: int) -> bytearray:
    """Compute mdrs below `limit` by propagating every factorisation."""
    values = bytearray(limit)
    for number in range(1, limit):
        values[number] = 1 + (number - 1) % 9

    for left in range(2, limit):
        last_right = min(left, (limit - 1) // left)
        for right in range(2, last_right + 1):
            product = left * right
            candidate = values[left] + values[right]
            if candidate > values[product]:
                values[product] = candidate
    return values


def sum_maximum_digital_root_sums(limit: int) -> int:
    return sum(maximum_digital_root_sum(limit)[2:])


if __name__ == "__main__":
    print(sum_maximum_digital_root_sums(1_000_000))
