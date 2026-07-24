"""
Project Euler Problem 321: Swapping Counters
https://projecteuler.net/problem=321

Sum the first forty n for which the minimum move count is triangular.

Answer: 2470433131948040
"""


def triangular_swap_sum(count: int) -> int:
    if count <= 0:
        return 0
    first = (2, 1)
    second = (5, 3)
    values = [1]
    if count > 1:
        values.append(3)
    while len(values) < count:
        x, y = first
        first = (3 * x + 4 * y + 5, 2 * x + 3 * y + 3)
        values.append(first[1])
        if len(values) == count:
            break
        x, y = second
        second = (3 * x + 4 * y + 5, 2 * x + 3 * y + 3)
        values.append(second[1])
    return sum(values)


if __name__ == "__main__":
    print(triangular_swap_sum(40))
