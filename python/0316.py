"""
Project Euler Problem 316: Numbers in Decimal Expansions
https://projecteuler.net/problem=316

Sum expected first-occurrence positions g(floor(10^16/n)), n=2..999999.

Answer: 542934735751917735
"""


def expected_occurrence_position(number: int) -> int:
    word = str(number)
    prefix = [0] * len(word)
    matched = 0
    for index in range(1, len(word)):
        while matched and word[index] != word[matched]:
            matched = prefix[matched - 1]
        if word[index] == word[matched]:
            matched += 1
        prefix[index] = matched

    # Expected waiting time for a word over ten equiprobable symbols is the
    # sum of 10^k over all border lengths k, including the full word.
    total = 0
    border = len(word)
    while border:
        total += 10 ** border
        border = prefix[border - 1]
    return total - len(word) + 1


def decimal_expansion_expectation_sum(limit: int, numerator: int) -> int:
    return sum(expected_occurrence_position(numerator // divisor)
               for divisor in range(2, limit + 1))


if __name__ == "__main__":
    print(decimal_expansion_expectation_sum(999_999, 10 ** 16))
