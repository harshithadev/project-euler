"""
Project Euler Problem 217: Balanced Numbers
https://projecteuler.net/problem=217

Find T(47) modulo 3^15.

Answer: 6273134
"""


def extend_distributions(
    counts: list[int], sums: list[int], digits: range, modulus: int
) -> tuple[list[int], list[int]]:
    next_counts = [0] * (len(counts) + 9)
    next_sums = [0] * len(next_counts)
    for digit_sum, (count, total) in enumerate(zip(counts, sums)):
        for digit in digits:
            index = digit_sum + digit
            next_counts[index] = (next_counts[index] + count) % modulus
            next_sums[index] = (
                next_sums[index] + total * 10 + count * digit
            ) % modulus
    return next_counts, next_sums


def balanced_sum(max_digits: int, modulus: int) -> int:
    total = 0
    right_counts, right_sums = [1], [0]
    left_counts, left_sums = [1], [0]

    for half_length in range(max_digits // 2 + 1):
        if half_length > 0:
            right_counts, right_sums = extend_distributions(
                right_counts, right_sums, range(10), modulus
            )
            if half_length == 1:
                left_counts, left_sums = extend_distributions(
                    [1], [0], range(1, 10), modulus
                )
            else:
                left_counts, left_sums = extend_distributions(
                    left_counts, left_sums, range(10), modulus
                )

        if half_length and 2 * half_length <= max_digits:
            place = pow(10, half_length, modulus)
            total += sum(
                left_sums[digit_sum] * right_counts[digit_sum] * place
                + right_sums[digit_sum] * left_counts[digit_sum]
                for digit_sum in range(len(left_counts))
            )

        if 2 * half_length + 1 <= max_digits:
            place = pow(10, half_length, modulus)
            total += sum(
                100 * left_sums[digit_sum] * right_counts[digit_sum] * place
                + 10 * right_sums[digit_sum] * left_counts[digit_sum]
                + 45
                * place
                * left_counts[digit_sum]
                * right_counts[digit_sum]
                for digit_sum in range(len(left_counts))
            )

        total %= modulus

    return total


if __name__ == "__main__":
    print(balanced_sum(47, 3 ** 15))
