"""
Project Euler Problem 546: The Floor's Revenge
https://projecteuler.net/problem=546

Find the sum of f_k(10^14), 2 <= k <= 10, modulo 1000000007.

Answer: 215656873
"""

MODULUS = 1_000_000_007


def direct_value(k, n):
    values = [1]
    for index in range(1, n + 1):
        values.append(values[-1] + values[index // k])
    return values[n]


def lifting_coefficients(k, depth):
    coefficients = [None] * (depth + 1)
    coefficients[0] = [
        [(remainder + 1 - k) % MODULUS, k] for remainder in range(k)
    ]
    for level in range(1, depth + 1):
        previous = coefficients[level - 1]
        totals = [
            sum(previous[digit][power] for digit in range(k)) % MODULUS
            for power in range(level + 1)
        ]
        running = [0] * (level + 1)
        coefficients[level] = []
        for digit in range(k):
            for power in range(level + 1):
                running[power] = (
                    running[power] + previous[digit][power]
                ) % MODULUS
            row = [0] * (level + 2)
            row[0] = (running[0] - totals[0]) % MODULUS
            for power in range(1, level + 1):
                row[power] = (
                    running[power] - totals[power] + totals[power - 1]
                ) % MODULUS
            row[-1] = totals[-1]
            coefficients[level].append(row)
    return coefficients


def floor_recurrence(k, n):
    quotients = [n]
    while quotients[-1] >= k:
        quotients.append(quotients[-1] // k)
    depth = len(quotients) - 1
    coefficients = lifting_coefficients(k, depth)
    maximum = k + depth + 10
    factorial = [1] * (maximum + 1)
    for value in range(1, maximum + 1):
        factorial[value] = factorial[value - 1] * value % MODULUS
    inverse = [1] * (maximum + 1)
    inverse[-1] = pow(factorial[-1], MODULUS - 2, MODULUS)
    for value in range(maximum, 0, -1):
        inverse[value - 1] = inverse[value] * value % MODULUS

    base = quotients[-1]
    vector = [
        factorial[base + level + 1]
        * inverse[level + 1]
        * inverse[base]
        % MODULUS
        for level in range(depth + 1)
    ]
    for level in range(depth - 1, -1, -1):
        digit = quotients[level] % k
        vector = [
            sum(
                coefficient * vector[position]
                for position, coefficient in enumerate(coefficients[row][digit])
            )
            % MODULUS
            for row in range(level + 1)
        ]
    return vector[0]


if __name__ == "__main__":
    assert direct_value(5, 10) == 18
    assert direct_value(7, 100) == 1003
    assert direct_value(2, 1000) == 264830889564
    print(sum(floor_recurrence(k, 10**14) for k in range(2, 11)) % MODULUS)
