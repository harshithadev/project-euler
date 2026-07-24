"""
Project Euler Problem 538: Maximum Quadrilaterals
https://projecteuler.net/problem=538

Find the sum of f(U_n) for 4 <= n <= 3000000.

Answer: 22472871503401097
"""

from bisect import bisect_left, insort


def maximum_quadrilateral_sum(limit, checkpoints=()):
    powers_of_three = [3**n for n in range(25)]
    sequence = [0] * (limit + 1)
    unique = set()
    for n in range(1, limit + 1):
        value = (
            1 << (3 * n).bit_count()
        ) + powers_of_three[n.bit_count()] + (n + 1).bit_count()
        sequence[n] = value
        unique.add(value)
    values = sorted(unique)
    indices = {value: index for index, value in enumerate(values)}
    counts = [0] * len(values)
    active = []
    best_area, best_perimeter, total = -1, 0, 0
    wanted, found = set(checkpoints), {}

    for n in range(1, limit + 1):
        value = sequence[n]
        index = indices[value]
        previous_copies = counts[index]
        if previous_copies == 0:
            insort(active, index)
        counts[index] += 1
        position = bisect_left(active, index)
        left = [value] * min(3, previous_copies)
        cursor = position - 1
        while len(left) < 3 and cursor >= 0:
            left.extend([values[active[cursor]]] * min(counts[active[cursor]], 3 - len(left)))
            cursor -= 1
        right = []
        cursor = position + 1
        while len(right) < 3 and cursor < len(active):
            right.extend([values[active[cursor]]] * min(counts[active[cursor]], 3 - len(right)))
            cursor += 1
        nearby = left[::-1] + [value] + right
        pivot = len(left)
        for start in range(pivot - 3, pivot + 1):
            if start < 0 or start + 4 > len(nearby):
                continue
            a, b, c, d = nearby[start : start + 4]
            if d >= a + b + c:
                continue
            perimeter = a + b + c + d
            area = (
                (perimeter - 2 * a)
                * (perimeter - 2 * b)
                * (perimeter - 2 * c)
                * (perimeter - 2 * d)
            )
            if (area, perimeter) > (best_area, best_perimeter):
                best_area, best_perimeter = area, perimeter
        if n in wanted:
            found[n] = best_perimeter
        if n >= 4:
            total += best_perimeter
    return total, found


if __name__ == "__main__":
    small_total, values = maximum_quadrilateral_sum(150, (5, 10, 150))
    assert values == {5: 59, 10: 118, 150: 3223}
    assert small_total == 234761
    print(maximum_quadrilateral_sum(3_000_000)[0])
