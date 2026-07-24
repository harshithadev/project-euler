"""
Project Euler Problem 366: Stone Game III
https://projecteuler.net/problem=366

Sum M(n) for n <= 10^18, modulo 10^8.

Answer: 88351299
"""


MODULUS = 100_000_000


def fibonacci_numbers(limit: int) -> list[int]:
    numbers = [0, 1, 2]
    while numbers[-1] <= limit:
        numbers.append(numbers[-1] + numbers[-2])
    return numbers


def stone_game_sum(limit: int) -> int:
    fibonacci = fibonacci_numbers(limit + 1)
    total = 0
    for index in range(2, len(fibonacci) - 1):
        current = fibonacci[index]
        if current > limit:
            break
        maximum_offset = min(
            fibonacci[index + 1] - 1, limit
        ) - current
        maximum_offset = min(
            maximum_offset, fibonacci[index - 1] - 1
        )
        if maximum_offset <= 0:
            continue

        subtracted = 0
        lower = 1
        stage = 0
        while True:
            remaining_index = index - 2 * stage
            if remaining_index < 1:
                break
            upper = min(
                maximum_offset,
                subtracted
                + (fibonacci[remaining_index] - 1) // 2,
            )
            if lower <= upper:
                count = upper - lower + 1
                total += (
                    (lower + upper) * count // 2
                    - count * subtracted
                )
                total %= MODULUS
            if remaining_index - 2 < 1:
                break
            lower = max(
                lower,
                subtracted
                + (fibonacci[remaining_index] + 1) // 2,
            )
            subtracted += fibonacci[remaining_index - 2]
            stage += 1
            if lower > maximum_offset:
                break
    return total


if __name__ == "__main__":
    print(stone_game_sum(10 ** 18))
