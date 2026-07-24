"""
Project Euler Problem 371: Licence Plates
https://projecteuler.net/problem=371

Find the expected number of plates needed to see a complementary pair.

Answer: 40.66368097
"""


def expected_plates(number_count: int = 1000) -> float:
    maximum_pairs = number_count // 2 - 1
    with_half = [0.0] * (maximum_pairs + 1)
    without_half = [0.0] * (maximum_pairs + 1)
    probability_zero = 1.0 / number_count
    probability_half = 1.0 / number_count

    duplicate_probability = maximum_pairs / number_count
    unchanged = duplicate_probability + probability_zero
    with_half[maximum_pairs] = 1.0 / (1.0 - unchanged)
    without_half[maximum_pairs] = (
        1.0 + probability_half * with_half[maximum_pairs]
    ) / (1.0 - unchanged)

    for pairs in range(maximum_pairs - 1, -1, -1):
        new_probability = (
            number_count - 2 * pairs - 2
        ) / number_count
        unchanged = pairs / number_count + probability_zero
        with_half[pairs] = (
            1.0 + new_probability * with_half[pairs + 1]
        ) / (1.0 - unchanged)
        without_half[pairs] = (
            1.0
            + probability_half * with_half[pairs]
            + new_probability * without_half[pairs + 1]
        ) / (1.0 - unchanged)
    return without_half[0]


if __name__ == "__main__":
    print(f"{expected_plates():.8f}")
