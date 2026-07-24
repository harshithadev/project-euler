"""
Project Euler Problem 419: Look and Say Sequence
https://projecteuler.net/problem=419

Find A(10^12), B(10^12), and C(10^12) modulo 2^30.

Answer: 998567458,1046245404,43363922
"""


MASK = (1 << 30) - 1


def look_and_say(value: str) -> str:
    result = []
    start = 0
    while start < len(value):
        end = start + 1
        while end < len(value) and value[end] == value[start]:
            end += 1
        result.extend((str(end - start), value[start]))
        start = end
    return "".join(result)


def split_secondary(value: str, index: int) -> bool:
    suffix = value[index:]
    if suffix.startswith("111"):
        return True
    if suffix == "1" or suffix.startswith(
        ("11", "122", "133", "2", "3111", "3222", "33")
    ):
        return False
    return True


def split_after(value: str, index: int) -> bool:
    suffix = value[index:]
    if suffix in ("1", "3"):
        return True
    if (
        suffix.startswith("122")
        or suffix.startswith("322")
    ):
        return split_secondary(value, index + 3)
    if suffix.startswith("2"):
        return split_secondary(value, index + 1)
    return False


def split_elements(value: str) -> list[str]:
    result = []
    start = 0
    for index in range(len(value)):
        if split_after(value, index):
            result.append(value[start:index + 1])
            start = index + 1
    if start < len(value):
        result.append(value[start:])
    return result


def matrix_multiply(left, right):
    size = len(left)
    result = [[0] * size for _ in range(size)]
    for row in range(size):
        for middle, coefficient in enumerate(left[row]):
            if coefficient:
                for column in range(size):
                    result[row][column] = (
                        result[row][column]
                        + coefficient * right[middle][column]
                    ) & MASK
    return result


def vector_multiply(vector, matrix):
    result = [0] * len(vector)
    for row, coefficient in enumerate(vector):
        if coefficient:
            for column in range(len(vector)):
                result[column] = (
                    result[column]
                    + coefficient * matrix[row][column]
                ) & MASK
    return result


def apply_matrix_power(vector, matrix, exponent: int):
    while exponent:
        if exponent & 1:
            vector = vector_multiply(vector, matrix)
        exponent //= 2
        if exponent:
            matrix = matrix_multiply(matrix, matrix)
    return vector


def decay_system(seed: str):
    seed_elements = split_elements(seed)
    elements = []
    indices = {}

    def add(element: str) -> None:
        if element not in indices:
            indices[element] = len(elements)
            elements.append(element)

    for element in seed_elements:
        add(element)
    position = 0
    while position < len(elements):
        for child in split_elements(
            look_and_say(elements[position])
        ):
            add(child)
        position += 1
    matrix = [
        [0] * len(elements) for _ in elements
    ]
    for index, element in enumerate(elements):
        for child in split_elements(look_and_say(element)):
            matrix[index][indices[child]] += 1
    digit_counts = [
        (
            element.count("1"),
            element.count("2"),
            element.count("3"),
        )
        for element in elements
    ]
    vector = [0] * len(elements)
    for element in seed_elements:
        vector[indices[element]] += 1
    return matrix, digit_counts, vector


def look_and_say_counts(index: int) -> tuple[int, int, int]:
    term = "1"
    for _ in range(1, min(index, 40)):
        term = look_and_say(term)
    if index <= 40:
        return tuple(term.count(digit) for digit in "123")
    assert tuple(
        term.count(digit) for digit in "123"
    ) == (31254, 20259, 11625)
    matrix, digit_counts, vector = decay_system(term)
    vector = apply_matrix_power(
        vector, matrix, index - 40
    )
    result = [0, 0, 0]
    for multiplicity, counts in zip(vector, digit_counts):
        for digit in range(3):
            result[digit] = (
                result[digit] + multiplicity * counts[digit]
            ) & MASK
    return tuple(result)


if __name__ == "__main__":
    assert look_and_say_counts(40) == (31254, 20259, 11625)
    print(*look_and_say_counts(10 ** 12), sep=",")
