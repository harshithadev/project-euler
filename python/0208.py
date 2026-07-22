"""
Project Euler Problem 208: Robot Walks
https://projecteuler.net/problem=208

Count closed journeys made from 70 one-fifth-circle arcs.

Answer: 331951449665644800
"""
from collections import defaultdict


def closed_walks(arcs: int) -> int:
    """Count walks whose five chord-direction totals are all equal."""
    if arcs % 5:
        return 0
    target = arcs // 5
    paths = {(0, 0, 0, 0, 0, 0): 1}

    for _ in range(arcs):
        next_paths = defaultdict(int)
        for state, count in paths.items():
            *direction_counts, heading = state

            anticlockwise = direction_counts.copy()
            if anticlockwise[heading] < target:
                anticlockwise[heading] += 1
                next_paths[(*anticlockwise, (heading + 1) % 5)] += count

            clockwise_heading = (heading - 1) % 5
            clockwise = direction_counts.copy()
            if clockwise[clockwise_heading] < target:
                clockwise[clockwise_heading] += 1
                next_paths[(*clockwise, clockwise_heading)] += count

        paths = next_paths

    final_counts = (target,) * 5
    return sum(count for state, count in paths.items() if state[:5] == final_counts)


if __name__ == "__main__":
    print(closed_walks(70))
