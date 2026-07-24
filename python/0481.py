"""
Project Euler Problem 481: Chef Showdown
https://projecteuler.net/problem=481

Find E(14), rounded to eight decimal places.

Answer: 729.12106947
"""


def next_chef(chef, mask):
    higher = mask & ~((1 << (chef + 1)) - 1)
    return (
        (higher & -higher).bit_length() - 1
        if higher
        else (mask & -mask).bit_length() - 1
    )


def game(skills):
    count = len(skills)
    win = [
        [[0.0] * count for _ in range(count)] for _ in range(1 << count)
    ]
    dishes = [[0.0] * count for _ in range(1 << count)]
    for chef in range(count):
        win[1 << chef][chef][chef] = 1.0

    for size in range(2, count + 1):
        for mask in range(1, 1 << count):
            if mask.bit_count() != size:
                continue
            chefs = [chef for chef in range(count) if mask & (1 << chef)]
            miss = []
            success_win = []
            success_dishes = []
            for chef in chefs:
                candidates = []
                for eliminated in chefs:
                    if eliminated == chef:
                        continue
                    smaller = mask ^ (1 << eliminated)
                    turn = next_chef(chef, smaller)
                    candidates.append(
                        (win[smaller][turn][chef], -eliminated, eliminated)
                    )
                best_chance = max(item[0] for item in candidates)
                tied = [
                    item[2]
                    for item in candidates
                    if abs(item[0] - best_chance) <= 1e-15
                ]
                eliminated = min(
                    tied,
                    key=lambda other: (
                        chefs.index(other) - chefs.index(chef)
                    )
                    % size,
                )
                smaller = mask ^ (1 << eliminated)
                turn = next_chef(chef, smaller)
                probability = skills[chef]
                miss.append(1 - probability)
                success_win.append(
                    [probability * value for value in win[smaller][turn]]
                )
                success_dishes.append(probability * dishes[smaller][turn])

            coefficients = [0.0] * size
            constants = [[0.0] * count for _ in range(size)]
            coefficient = 1.0
            constant = [0.0] * count
            for index in range(size - 1, -1, -1):
                coefficient *= miss[index]
                constant = [
                    miss[index] * value + success_win[index][chef]
                    for chef, value in enumerate(constant)
                ]
                coefficients[index] = coefficient
                constants[index] = constant
            first_win = [
                value / (1 - coefficients[0]) for value in constants[0]
            ]
            for index, chef in enumerate(chefs):
                win[mask][chef] = [
                    coefficients[index] * first_win[winner]
                    + constants[index][winner]
                    for winner in range(count)
                ]

            coefficients = [0.0] * size
            constants_scalar = [0.0] * size
            coefficient = 1.0
            constant_scalar = 0.0
            for index in range(size - 1, -1, -1):
                coefficient *= miss[index]
                constant_scalar = (
                    1
                    + miss[index] * constant_scalar
                    + success_dishes[index]
                )
                coefficients[index] = coefficient
                constants_scalar[index] = constant_scalar
            first_dishes = constants_scalar[0] / (1 - coefficients[0])
            for index, chef in enumerate(chefs):
                dishes[mask][chef] = (
                    coefficients[index] * first_dishes
                    + constants_scalar[index]
                )
    return win, dishes


def fibonacci_skills(count):
    fib = [0, 1]
    while len(fib) <= count + 1:
        fib.append(fib[-1] + fib[-2])
    return [fib[index] / fib[count + 1] for index in range(1, count + 1)]


if __name__ == "__main__":
    wins, expected = game([0.25, 0.5, 1.0])
    assert abs(wins[7][0][0] - 0.29375) < 1e-12
    wins, expected = game(fibonacci_skills(7))
    assert f"{expected[127][0]:.8f}" == "42.28176050"
    wins, expected = game(fibonacci_skills(14))
    print(f"{expected[(1 << 14) - 1][0]:.8f}")
