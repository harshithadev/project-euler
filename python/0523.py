"""
Project Euler Problem 523: First Sort I
https://projecteuler.net/problem=523

Find E(30), rounded to two decimal places.

Answer: 37125450.44
"""


def expected_steps(size):
    return sum((2 ** (position - 1) - 1) / position for position in range(1, size + 1))


def first_sort(permutation):
    steps = 0
    while permutation != sorted(permutation):
        for index in range(len(permutation) - 1):
            if permutation[index] > permutation[index + 1]:
                value = permutation.pop(index + 1)
                permutation.insert(0, value)
                steps += 1
                break
    return steps


if __name__ == "__main__":
    assert first_sort([4, 1, 3, 2]) == 5
    assert expected_steps(4) == 3.25
    assert round(expected_steps(10), 3) == 115.725
    print(f"{expected_steps(30):.2f}")
