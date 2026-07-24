"""
Project Euler Problem 553: Power Sets of Power Sets
https://projecteuler.net/problem=553

Find C(10000, 10) modulo 1000000007.

Answer: 57717170
"""

MODULUS = 1_000_000_007
NTT_MODULI = ((998244353, 3), (1004535809, 3), (469762049, 3))


def transform(values, modulus, root, inverse=False):
    size, target = len(values), 0
    for position in range(1, size):
        bit = size >> 1
        while target & bit:
            target ^= bit
            bit >>= 1
        target ^= bit
        if position < target:
            values[position], values[target] = values[target], values[position]
    length = 2
    while length <= size:
        omega = pow(root, (modulus - 1) // length, modulus)
        if inverse:
            omega = pow(omega, modulus - 2, modulus)
        for start in range(0, size, length):
            factor = 1
            for offset in range(length // 2):
                left = values[start + offset]
                right = values[start + offset + length // 2] * factor % modulus
                values[start + offset] = (left + right) % modulus
                values[start + offset + length // 2] = (left - right) % modulus
                factor = factor * omega % modulus
        length *= 2
    if inverse:
        factor = pow(size, modulus - 2, modulus)
        for index in range(size):
            values[index] = values[index] * factor % modulus


def ntt_convolution(left, right, modulus, root):
    needed = len(left) + len(right) - 1
    size = 1
    while size < needed:
        size *= 2
    a = [value % modulus for value in left] + [0] * (size - len(left))
    b = [value % modulus for value in right] + [0] * (size - len(right))
    transform(a, modulus, root)
    transform(b, modulus, root)
    for index in range(size):
        a[index] = a[index] * b[index] % modulus
    transform(a, modulus, root, True)
    return a[:needed]


def convolution(left, right, limit):
    needed = min(len(left) + len(right) - 1, limit)
    if len(left) * len(right) <= 20_000:
        result = [0] * needed
        for i, a in enumerate(left):
            for j in range(min(len(right), needed - i)):
                result[i + j] = (result[i + j] + a * right[j]) % MODULUS
        return result
    residues = [
        ntt_convolution(left, right, modulus, root)
        for modulus, root in NTT_MODULI
    ]
    first, second, third = (entry[0] for entry in NTT_MODULI)
    first_second = first * second
    inverse_first = pow(first, -1, second)
    inverse_both = pow(first_second, -1, third)
    result = [0] * needed
    for index in range(needed):
        x = residues[0][index]
        x += first * ((residues[1][index] - x) * inverse_first % second)
        x += first_second * (
            (residues[2][index] - x) * inverse_both % third
        )
        result[index] = x % MODULUS
    return result


def polynomial_inverse(polynomial, degree):
    result, width = [pow(polynomial[0], MODULUS - 2, MODULUS)], 1
    while width < degree:
        width = min(2 * width, degree)
        correction = convolution(polynomial[:width], result, width)
        correction[0] = (2 - correction[0]) % MODULUS
        for index in range(1, len(correction)):
            correction[index] = -correction[index] % MODULUS
        result = convolution(result, correction, width)
    return result[:degree]


def polynomial_log(polynomial, degree, inverses):
    derivative = [
        index * polynomial[index] % MODULUS
        for index in range(1, min(len(polynomial), degree))
    ]
    quotient = convolution(
        derivative, polynomial_inverse(polynomial, degree), degree - 1
    )
    return [0] + [
        quotient[index - 1] * inverses[index] % MODULUS
        for index in range(1, degree)
    ]


def polynomial_power(polynomial, exponent, degree):
    result = [1]
    while exponent:
        if exponent & 1:
            result = convolution(result, polynomial, degree)
        exponent //= 2
        if exponent:
            polynomial = convolution(polynomial, polynomial, degree)
    return result


def factorial_tables(n):
    factorial = [1] * (n + 1)
    for value in range(1, n + 1):
        factorial[value] = factorial[value - 1] * value % MODULUS
    inverse_factorial = [1] * (n + 1)
    inverse_factorial[-1] = pow(factorial[-1], MODULUS - 2, MODULUS)
    for value in range(n, 0, -1):
        inverse_factorial[value - 1] = (
            inverse_factorial[value] * value % MODULUS
        )
    inverses = [0, 1] + [0] * (n - 1)
    for value in range(2, n + 1):
        inverses[value] = (
            MODULUS - MODULUS // value * inverses[MODULUS % value] % MODULUS
        )
    return factorial, inverse_factorial, inverses


def connected_series(n, inverse_factorial, inverses):
    powers = [1] * (n + 1)
    for index in range(1, n + 1):
        powers[index] = powers[index - 1] * 2 % (MODULUS - 1)
    all_hypergraphs = [
        pow(2, (powers[index] - 1) % (MODULUS - 1), MODULUS)
        * inverse_factorial[index]
        % MODULUS
        for index in range(n + 1)
    ]
    exclusion = [
        value if index % 2 == 0 else -value % MODULUS
        for index, value in enumerate(inverse_factorial)
    ]
    without_isolates = convolution(all_hypergraphs, exclusion, n + 1)
    without_isolates[0] = 1
    return polynomial_log(without_isolates, n + 1, inverses)


def power_set_count(n, k, series=None, tables=None):
    if tables is None:
        tables = factorial_tables(n)
    factorial, inverse_factorial, inverses = tables
    if series is None:
        series = connected_series(n, inverse_factorial, inverses)
    powered = polynomial_power(series[: n + 1], k, n + 1)
    product = convolution(powered, inverse_factorial[: n + 1], n + 1)
    return factorial[n] * product[n] % MODULUS * inverse_factorial[k] % MODULUS


if __name__ == "__main__":
    tables = factorial_tables(10_000)
    series = connected_series(10_000, tables[1], tables[2])
    assert power_set_count(2, 1, series, tables) == 6
    assert power_set_count(3, 1, series, tables) == 111
    assert power_set_count(4, 2, series, tables) == 486
    assert power_set_count(100, 10, series, tables) == 728209718
    print(power_set_count(10_000, 10, series, tables))
