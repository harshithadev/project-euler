"""
Project Euler Problem 164: Three Consecutive Digital Sum Limit
https://projecteuler.net/problem=164

Count 20-digit numbers whose every three consecutive digits sum to at most 9.

Answer: 378158756814587
"""


def constrained_numbers(length: int) -> int:
    if length == 1:
        return 9
    states = {
        (first, second): 1
        for first in range(1, 10)
        for second in range(10)
    }
    for _ in range(2, length):
        next_states = {}
        for (before, previous), count in states.items():
            for digit in range(10 - before - previous):
                key = previous, digit
                next_states[key] = next_states.get(key, 0) + count
        states = next_states
    return sum(states.values())


if __name__ == "__main__":
    print(constrained_numbers(20))
