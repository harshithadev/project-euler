"""
Project Euler Problem 341: Golomb's Self-describing Sequence
https://projecteuler.net/problem=341

Sum G(n^3) for 1 <= n < 10^6.

Answer: 56098610614277014
"""


def golomb_values_through_position(maximum_position: int) -> list[int]:
    """Build enough Golomb values to invert all requested positions."""
    golomb = [0, 1]
    weighted_positions = 1
    index = 2
    while weighted_positions < maximum_position:
        value = 1 + golomb[
            index - golomb[golomb[index - 1]]
        ]
        golomb.append(value)
        weighted_positions += index * value
        index += 1
    return golomb


def cubic_golomb_sum(limit: int) -> int:
    golomb = golomb_values_through_position(
        (limit - 1) ** 3
    )
    block = 1
    block_start_position = 0
    block_end_position = 1
    value_before_block = 0
    value_at_block_end = 1
    total = 0

    for base in range(1, limit):
        position = base ** 3
        while block_end_position < position:
            block += 1
            block_start_position = block_end_position
            block_end_position += block * golomb[block]
            value_before_block = value_at_block_end
            value_at_block_end += golomb[block]

        total += value_before_block + (
            position - block_start_position + block - 1
        ) // block
    return total


if __name__ == "__main__":
    print(cubic_golomb_sum(1_000_000))
