"""
Project Euler Problem 544: Chromatic Conundrum
https://projecteuler.net/problem=544

Find S(9, 10, 1112131415) modulo 1000000007.

Answer: 640432376
"""

MODULUS = 1_000_000_007
EMPTY = -1


def polynomial_value(coefficients, value):
    result = 0
    for coefficient in reversed(coefficients):
        result = (result * value + coefficient) % MODULUS
    return result


def chromatic_polynomial(rows, columns):
    def canonical(state):
        mapping, next_label, result = {}, 0, []
        for label in state:
            if label == EMPTY:
                result.append(EMPTY)
            else:
                if label not in mapping:
                    mapping[label] = next_label
                    next_label += 1
                result.append(mapping[label])
        return tuple(result)

    def add(target, polynomial, new_count=None):
        if new_count is None:
            while len(target) < len(polynomial):
                target.append(0)
            for degree, coefficient in enumerate(polynomial):
                target[degree] = (target[degree] + coefficient) % MODULUS
        else:
            while len(target) <= len(polynomial):
                target.append(0)
            for degree, coefficient in enumerate(polynomial):
                target[degree] = (
                    target[degree] - new_count * coefficient
                ) % MODULUS
                target[degree + 1] = (target[degree + 1] + coefficient) % MODULUS

    start = (EMPTY,) * rows
    states = {start: [1]}
    for column in range(columns):
        for row in range(rows):
            updated = {}
            for state, polynomial in states.items():
                label_count = max(state) + 1
                forbidden = set()
                if row:
                    forbidden.add(state[row - 1])
                if column:
                    forbidden.add(state[row])
                for label in range(label_count):
                    if label in forbidden:
                        continue
                    changed = list(state)
                    changed[row] = label
                    new_state = canonical(changed)
                    add(updated.setdefault(new_state, []), polynomial)
                changed = list(state)
                changed[row] = label_count
                new_state = canonical(changed)
                add(updated.setdefault(new_state, []), polynomial, label_count)
            states = updated
    result = []
    for polynomial in states.values():
        add(result, polynomial)
    return result


def interpolate_consecutive(values, x):
    degree = len(values) - 1
    if 0 <= x <= degree:
        return values[x]
    x %= MODULUS
    factorial = [1] * (degree + 1)
    for n in range(1, degree + 1):
        factorial[n] = factorial[n - 1] * n % MODULUS
    inverse_factorial = [1] * (degree + 1)
    inverse_factorial[-1] = pow(factorial[-1], MODULUS - 2, MODULUS)
    for n in range(degree, 0, -1):
        inverse_factorial[n - 1] = inverse_factorial[n] * n % MODULUS
    prefix, suffix = [1] * (degree + 2), [1] * (degree + 2)
    for n in range(degree + 1):
        prefix[n + 1] = prefix[n] * (x - n) % MODULUS
    for n in range(degree, -1, -1):
        suffix[n] = suffix[n + 1] * (x - n) % MODULUS
    result = 0
    for n, value in enumerate(values):
        term = (
            value
            * prefix[n]
            * suffix[n + 1]
            * inverse_factorial[n]
            * inverse_factorial[degree - n]
        )
        result += -term if (degree - n) & 1 else term
    return result % MODULUS


def coloring_sum(rows, columns, colors):
    polynomial = chromatic_polynomial(rows, columns)
    samples, total = [0], 0
    for number in range(1, rows * columns + 2):
        total = (total + polynomial_value(polynomial, number)) % MODULUS
        samples.append(total)
    return interpolate_consecutive(samples, colors)


if __name__ == "__main__":
    square = chromatic_polynomial(2, 2)
    assert polynomial_value(square, 3) == 18
    assert polynomial_value(square, 20) == 130340
    assert polynomial_value(chromatic_polynomial(3, 4), 6) == 102923670
    assert coloring_sum(4, 4, 15) == 325951319
    print(coloring_sum(9, 10, 1112131415))
