"""
Project Euler Problem 222: Sphere Packing
https://projecteuler.net/problem=222

Find the shortest pipe length for balls of radii 30 mm through 50 mm.

Answer: 1590933
"""
from math import sqrt


def centre_distance(first: int, second: int, pipe_radius: int) -> float:
    return 2 * sqrt(pipe_radius * (first + second - pipe_radius))


def optimal_radius_order(minimum: int, maximum: int) -> list[int]:
    """The anti-Monge edge costs give a descending-even, ascending-odd path."""
    same_parity = list(range(maximum, minimum - 1, -2))
    other_parity_start = minimum if minimum % 2 != maximum % 2 else minimum + 1
    other_parity = list(range(other_parity_start, maximum + 1, 2))
    return same_parity + other_parity


def shortest_pipe_length(minimum: int, maximum: int, pipe_radius: int) -> float:
    order = optimal_radius_order(minimum, maximum)
    return (
        order[0]
        + order[-1]
        + sum(
            centre_distance(first, second, pipe_radius)
            for first, second in zip(order, order[1:])
        )
    )


if __name__ == "__main__":
    print(round(1_000 * shortest_pipe_length(30, 50, 50)))
