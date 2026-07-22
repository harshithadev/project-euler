"""
Project Euler Problem 178: Step Numbers
https://projecteuler.net/problem=178

Count pandigital step numbers below 10^40.

Answer: 126461847755
"""


def pandigital_step_numbers(maximum_digits: int, base: int = 10) -> int:
    """Track the final digit and mask of digits seen for every length."""
    full_mask = (1 << base) - 1
    states = [[0] * (1 << base) for _ in range(base)]
    for first in range(1, base):
        states[first][1 << first] = 1
    total = sum(row[full_mask] for row in states)

    for _ in range(1, maximum_digits):
        next_states = [[0] * (1 << base) for _ in range(base)]
        for last, masks in enumerate(states):
            for mask, count in enumerate(masks):
                if count == 0:
                    continue
                if last > 0:
                    digit = last - 1
                    next_states[digit][mask | 1 << digit] += count
                if last + 1 < base:
                    digit = last + 1
                    next_states[digit][mask | 1 << digit] += count
        states = next_states
        total += sum(row[full_mask] for row in states)
    return total


if __name__ == "__main__":
    print(pandigital_step_numbers(40))
