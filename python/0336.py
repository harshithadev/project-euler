"""
Project Euler Problem 336: Maximix Arrangements
https://projecteuler.net/problem=336

Find the 2011th lexicographic maximix arrangement of eleven carriages.

Answer: CAGBIHEFJDK
"""


def reverse_suffix(arrangement: str, start: int) -> str:
    return arrangement[:start] + arrangement[start:][::-1]


def maximix_arrangements(length: int) -> list[str]:
    """Construct every worst case by reversing Simon's sorting steps."""
    sorted_train = "".join(
        chr(ord("A") + index) for index in range(length)
    )
    states = [reverse_suffix(sorted_train, length - 2)]

    for fixed_position in range(length - 3, -1, -1):
        predecessors = []
        for state in states:
            partly_reversed = reverse_suffix(state, fixed_position)
            for split in range(fixed_position + 1, length - 1):
                predecessors.append(
                    reverse_suffix(partly_reversed, split)
                )
        states = predecessors
    return sorted(states)


def maximix_at_rank(length: int, rank: int) -> str:
    return maximix_arrangements(length)[rank - 1]


if __name__ == "__main__":
    print(maximix_at_rank(11, 2011))
