"""
Project Euler Problem 402: Integer-valued Polynomials
https://projecteuler.net/problem=402

Find the last nine digits of sum(S(F_k)) through k=1234567890123.

Answer: 356019862
"""


MODULUS = 10 ** 9
DIVISORS = (1, 2, 3, 4, 6, 8, 12, 24)


def valid_residues() -> dict[int, list[tuple[int, int, int]]]:
    result = {}
    for modulus in DIVISORS:
        triples = []
        for a in range(modulus):
            for b in range(modulus):
                for c in range(modulus):
                    if all(
                        (
                            n ** 4 + a * n ** 3
                            + b * n * n + c * n
                        ) % modulus == 0
                        for n in range(1, 5)
                    ):
                        triples.append((a, b, c))
        result[modulus] = triples
    return result


RESIDUES = valid_residues()


def polynomial_sum(bound: int) -> int:
    if bound <= 0:
        return 0
    divisible_counts = {}
    for modulus in DIVISORS:
        quotient, remainder = divmod(bound, modulus)
        counts = [quotient] * modulus
        for residue in range(1, remainder + 1):
            counts[residue] += 1
        divisible_counts[modulus] = sum(
            counts[a] * counts[b] * counts[c]
            for a, b, c in RESIDUES[modulus]
        )
    exact_counts = {}
    for modulus in reversed(DIVISORS):
        exact_counts[modulus] = (
            divisible_counts[modulus]
            - sum(
                exact_counts[multiple]
                for multiple in DIVISORS
                if multiple > modulus
                and multiple % modulus == 0
            )
        )
    return sum(
        modulus * exact_counts[modulus]
        for modulus in DIVISORS
    )


def cubic_coefficients() -> list[tuple[int, int, int, int]]:
    result = []
    for residue in range(24):
        values = [
            polynomial_sum(residue + 24 * step)
            for step in range(4)
        ]
        result.append((
            values[0],
            values[1] - values[0],
            values[2] - 2 * values[1] + values[0],
            values[3] - 3 * values[2]
            + 3 * values[1] - values[0],
        ))
    return result


def matrix_multiply(left, right, modulus):
    size = len(left)
    result = [[0] * size for _ in range(size)]
    for row in range(size):
        for middle in range(size):
            factor = left[row][middle]
            if factor:
                for column in range(size):
                    result[row][column] = (
                        result[row][column]
                        + factor * right[middle][column]
                    ) % modulus
    return result


def matrix_vector_multiply(matrix, vector, modulus):
    return [
        sum(
            coefficient * value
            for coefficient, value in zip(row, vector)
        ) % modulus
        for row in matrix
    ]


def monomial_matrix(a: int, b: int, c: int, d: int,
                    modulus: int):
    matrix = [[0] * 10 for _ in range(10)]
    matrix[0][0] = 1
    matrix[1][1], matrix[1][2] = a, b
    matrix[2][1], matrix[2][2] = c, d
    matrix[3][3:6] = (
        a * a % modulus,
        2 * a * b % modulus,
        b * b % modulus,
    )
    matrix[4][3:6] = (
        a * c % modulus,
        (a * d + b * c) % modulus,
        b * d % modulus,
    )
    matrix[5][3:6] = (
        c * c % modulus,
        2 * c * d % modulus,
        d * d % modulus,
    )
    matrix[6][6:10] = (
        a ** 3 % modulus,
        3 * a * a * b % modulus,
        3 * a * b * b % modulus,
        b ** 3 % modulus,
    )
    matrix[7][6:10] = (
        a * a * c % modulus,
        (a * a * d + 2 * a * b * c) % modulus,
        (2 * a * b * d + b * b * c) % modulus,
        b * b * d % modulus,
    )
    matrix[8][6:10] = (
        a * c * c % modulus,
        (2 * a * c * d + b * c * c) % modulus,
        (a * d * d + 2 * b * c * d) % modulus,
        b * d * d % modulus,
    )
    matrix[9][6:10] = (
        c ** 3 % modulus,
        3 * c * c * d % modulus,
        3 * c * d * d % modulus,
        d ** 3 % modulus,
    )
    return matrix


def augmented_matrix(monomials):
    matrix = [[0] * 14 for _ in range(14)]
    for row in range(10):
        matrix[row][:10] = monomials[row]
    matrix[10][0] = matrix[10][10] = 1
    matrix[11][:10] = monomials[2]
    matrix[11][11] = 1
    matrix[12][:10] = monomials[5]
    matrix[12][12] = 1
    matrix[13][:10] = monomials[9]
    matrix[13][13] = 1
    return matrix


def subsequence_sums(
    first_index: int,
    term_count: int,
    fibonacci: list[int],
    matrix_powers,
    modulus: int,
) -> tuple[int, int, int, int]:
    x_value = fibonacci[first_index + 1]
    y_value = fibonacci[first_index]
    vector = [0] * 14
    vector[:10] = [
        1,
        x_value,
        y_value,
        x_value * x_value % modulus,
        x_value * y_value % modulus,
        y_value * y_value % modulus,
        x_value ** 3 % modulus,
        x_value * x_value * y_value % modulus,
        x_value * y_value * y_value % modulus,
        y_value ** 3 % modulus,
    ]
    vector[10:] = [
        1, y_value, y_value * y_value % modulus,
        y_value ** 3 % modulus,
    ]
    steps = term_count - 1
    bit = 0
    while steps:
        if steps & 1:
            vector = matrix_vector_multiply(
                matrix_powers[bit], vector, modulus
            )
        steps //= 2
        bit += 1
    return tuple(vector[10:])


def fibonacci_polynomial_sum(maximum_index: int) -> int:
    coefficients = cubic_coefficients()
    large_modulus = 24 ** 3 * 6 * MODULUS
    fibonacci = [0, 1]
    for _ in range(2, 50):
        fibonacci.append(
            (fibonacci[-1] + fibonacci[-2]) % large_modulus
        )
    step_matrix = monomial_matrix(
        fibonacci[25],
        fibonacci[24],
        fibonacci[24],
        fibonacci[23],
        large_modulus,
    )
    powers = [augmented_matrix(step_matrix)]
    for _ in range(1, (maximum_index // 24 + 2).bit_length()):
        powers.append(matrix_multiply(
            powers[-1], powers[-1], large_modulus
        ))
    fibonacci_mod_24 = [0, 1]
    for _ in range(2, 24):
        fibonacci_mod_24.append(
            (fibonacci_mod_24[-1] + fibonacci_mod_24[-2]) % 24
        )

    modulus_six = 6 * MODULUS
    total = 0
    for index_residue in range(24):
        first_index = (
            index_residue
            if index_residue >= 2 else index_residue + 24
        )
        if first_index > maximum_index:
            continue
        term_count = (
            1 + (maximum_index - first_index) // 24
        )
        sum_zero, sum_one, sum_two, sum_three = (
            subsequence_sums(
                first_index, term_count, fibonacci,
                powers, large_modulus,
            )
        )
        residue = fibonacci_mod_24[index_residue]
        modulus_one = 24 * modulus_six
        modulus_two = 24 ** 2 * modulus_six
        modulus_three = 24 ** 3 * modulus_six
        sum_t = (
            (
                sum_one % modulus_one
                - residue * (term_count % modulus_one)
            ) % modulus_one // 24
        ) % modulus_six
        sum_t_squared = (
            (
                sum_two % modulus_two
                - 2 * residue * (sum_one % modulus_two)
                + residue ** 2 * (term_count % modulus_two)
            ) % modulus_two // 24 ** 2
        ) % modulus_six
        sum_t_cubed = (
            (
                sum_three % modulus_three
                - 3 * residue * (sum_two % modulus_three)
                + 3 * residue ** 2
                * (sum_one % modulus_three)
                - residue ** 3
                * (term_count % modulus_three)
            ) % modulus_three // 24 ** 3
        ) % modulus_six
        choose_two_sum = (
            (sum_t_squared - sum_t) % (2 * MODULUS)
            // 2
        )
        choose_three_sum = (
            (
                sum_t_cubed - 3 * sum_t_squared + 2 * sum_t
            ) % (6 * MODULUS) // 6
        )
        constant, linear, quadratic, cubic = (
            coefficients[residue]
        )
        total = (
            total
            + constant * term_count
            + linear * sum_t
            + quadratic * choose_two_sum
            + cubic * choose_three_sum
        ) % MODULUS
    return total


if __name__ == "__main__":
    assert polynomial_sum(10) == 1972
    assert polynomial_sum(10000) == 2024258331114
    print(f"{fibonacci_polynomial_sum(1234567890123):09d}")
