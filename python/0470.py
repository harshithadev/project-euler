"""
Project Euler Problem 470: Super Ramvok
https://projecteuler.net/problem=470

Find F(20).

Answer: 147668794
"""

from math import comb


def ramvok_profit(values, cost):
    if cost == 0:
        return float(values[-1])
    best = expectation = 0.0
    for turns in range(1, int(values[-1] / cost) + 2):
        expectation = sum(max(value, expectation) for value in values) / len(
            values
        )
        best = max(best, expectation - cost * turns)
    return best


def mask_profits(mask, dimension):
    values = [
        face + 1 for face in range(dimension) if mask & (1 << face)
    ]
    best = [0.0] * (dimension + 1)
    best[0] = float(values[-1])
    expectation = 0.0
    below = 0
    total = sum(values)
    prefix = []
    running = 0
    for value in values:
        running += value
        prefix.append(running)
    for turns in range(1, values[-1] + 1):
        while below < len(values) and values[below] < expectation:
            below += 1
        lower_sum = prefix[below - 1] if below else 0
        expectation = (
            expectation * below + total - lower_sum
        ) / len(values)
        for cost in range(1, min(dimension, int(expectation / turns)) + 1):
            best[cost] = max(best[cost], expectation - cost * turns)
    return best


def visit_counts(dimension):
    # Solve v(I-Q)=e_d by Gauss-Jordan elimination.
    matrix = [[0.0] * (2 * dimension) for _ in range(dimension)]
    for state in range(1, dimension + 1):
        row = state - 1
        matrix[row][row] = 1.0
        matrix[row][dimension + row] = 1.0
        if state > 1:
            matrix[row][state - 2] -= state / dimension
        if state < dimension:
            matrix[row][state] -= (dimension - state) / dimension

    for column in range(dimension):
        pivot = max(
            range(column, dimension),
            key=lambda row: abs(matrix[row][column]),
        )
        matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
        factor = matrix[column][column]
        matrix[column] = [value / factor for value in matrix[column]]
        for row in range(dimension):
            if row != column:
                factor = matrix[row][column]
                matrix[row] = [
                    value - factor * pivot_value
                    for value, pivot_value in zip(
                        matrix[row], matrix[column]
                    )
                ]
    return [0.0] + matrix[dimension - 1][dimension:]


def super_ramvok(dimension):
    visits = visit_counts(dimension)
    profit_sums = [
        [0.0] * (dimension + 1) for _ in range(dimension + 1)
    ]
    for mask in range(1, 1 << dimension):
        visible = mask.bit_count()
        profits = mask_profits(mask, dimension)
        for cost, profit in enumerate(profits):
            profit_sums[visible][cost] += profit

    totals = []
    for cost in range(dimension + 1):
        totals.append(
            sum(
                visits[visible]
                * profit_sums[visible][cost]
                / comb(dimension, visible)
                for visible in range(1, dimension + 1)
            )
        )
    return totals


def combined_profit(maximum_dimension):
    return int(
        sum(
            sum(super_ramvok(dimension))
            for dimension in range(4, maximum_dimension + 1)
        )
        + 0.5
    )


if __name__ == "__main__":
    assert abs(ramvok_profit([1, 2, 3, 4], 0.2) - 2.65) < 1e-9
    assert abs(super_ramvok(6)[1] - 208.3) < 1e-6
    print(combined_profit(20))
