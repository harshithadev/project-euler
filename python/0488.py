"""
Project Euler Problem 488: Unbalanced Nim
https://projecteuler.net/problem=488

Find the last nine digits of F(10^18).

Answer: 216737278
"""


def bounded_xor_count(first_bound, second_bound, xor_bound):
    counts = [0] * 8
    sums = [0] * 8
    counts[7] = 1
    for position in range(
        max(first_bound, second_bound, xor_bound).bit_length() - 1,
        -1,
        -1,
    ):
        bound_bits = (
            first_bound >> position & 1,
            second_bound >> position & 1,
            xor_bound >> position & 1,
        )
        next_counts = [0] * 8
        next_sums = [0] * 8
        for state in range(8):
            for first_bit in (0, 1):
                for second_bit in (0, 1):
                    xor_bit = first_bit ^ second_bit
                    bits = first_bit, second_bit, xor_bit
                    tight = (
                        state >> 2 & 1,
                        state >> 1 & 1,
                        state & 1,
                    )
                    if any(
                        tight[index] and bits[index] > bound_bits[index]
                        for index in range(3)
                    ):
                        continue
                    next_tight = tuple(
                        int(tight[index] and bits[index] == bound_bits[index])
                        for index in range(3)
                    )
                    next_state = (
                        next_tight[0] * 4
                        + next_tight[1] * 2
                        + next_tight[2]
                    )
                    next_counts[next_state] += counts[state]
                    next_sums[next_state] += sums[state]
                    next_sums[next_state] += (
                        counts[state] * sum(bits) * (1 << position)
                    )
        counts, sums = next_counts, next_sums
    return sum(counts), sum(sums)


def losing_sum(limit):
    ordered_count = ordered_sum = 0
    for mask in range(8):
        bounds = [
            1 if mask & (1 << index) else limit for index in range(3)
        ]
        count, total = bounded_xor_count(*bounds)
        sign = -1 if mask.bit_count() % 2 else 1
        ordered_count += sign * count
        ordered_sum += sign * total
    return (ordered_sum - 3 * ordered_count) // 6


if __name__ == "__main__":
    assert losing_sum(8) == 42
    assert losing_sum(128) == 496062
    print(f"{losing_sum(10**18) % 10**9:09d}")
