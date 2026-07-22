"""
Project Euler Problem 219: Skew-cost Coding
https://projecteuler.net/problem=219

Find Cost(10^9) when zero costs 1 and one costs 4.

Answer: 64564225042
"""


def minimum_code_cost(size: int) -> int:
    """Greedily expand the cheapest leaves, batching equal-cost leaves."""
    if size < 1:
        raise ValueError("code size must be positive")

    leaves_by_cost = [0] * 256
    leaves_by_cost[0] = 1
    expansions = size - 1
    total_cost = 0
    cost = 0

    while expansions:
        expanded = min(leaves_by_cost[cost], expansions)
        leaves_by_cost[cost] -= expanded
        leaves_by_cost[cost + 1] += expanded
        leaves_by_cost[cost + 4] += expanded
        total_cost += expanded * (cost + 5)
        expansions -= expanded
        if leaves_by_cost[cost] == 0:
            cost += 1

    return total_cost


if __name__ == "__main__":
    print(minimum_code_cost(10 ** 9))
