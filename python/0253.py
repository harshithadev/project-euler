"""
Project Euler Problem 253: Tidying Up A
https://projecteuler.net/problem=253

Find the expected maximum number of connected segments encountered while
randomly assembling a 40-piece caterpillar.

Answer: 11.492847
"""
from collections import defaultdict
from functools import cache


@cache
def gap_transitions(state: tuple[int, ...]) -> tuple[tuple[tuple[int, ...], int], ...]:
    transitions: dict[tuple[int, ...], int] = defaultdict(int)
    position = 0
    while position < len(state):
        gap = state[position]
        end = position + 1
        while end < len(state) and state[end] == gap:
            end += 1
        equal_gaps = end - position
        other_gaps = state[:position] + state[position + 1:]

        if gap == 1:
            transitions[other_gaps] += equal_gaps
        else:
            transitions[tuple(sorted(other_gaps + (gap - 1,)))] += 2 * equal_gaps
            remaining = gap - 1
            for left in range(1, remaining // 2 + 1):
                right = remaining - left
                multiplicity = 1 if left == right else 2
                transitions[tuple(sorted(other_gaps + (left, right)))] += (
                    multiplicity * equal_gaps
                )
        position = end
    return tuple(transitions.items())


@cache
def expected_maximum(state: tuple[int, ...], maximum: int) -> float:
    if not state:
        return float(maximum)
    expectation = 0.0
    remaining_pieces = sum(state)
    for next_state, ways in gap_transitions(state):
        next_maximum = max(maximum, len(next_state))
        expectation += ways * expected_maximum(next_state, next_maximum)
    return expectation / remaining_pieces


def expected_segment_maximum(pieces: int) -> float:
    # Read the random order backwards: start with one full segment and remove
    # pieces.  The sequence of segment counts has the same maximum.
    return expected_maximum((pieces,), 1)


if __name__ == "__main__":
    print(f"{expected_segment_maximum(40):.6f}")
