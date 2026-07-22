"""
Project Euler Problem 156: Counting Digits
https://projecteuler.net/problem=156

Sum every n for which the count of a digit d in 0 through n equals n.

Answer: 21295121502550
"""


def digit_count(number: int, digit: int) -> int:
    """Count a nonzero decimal digit in all integers from 0 through number."""
    total = 0
    place = 1
    while place <= number:
        lower = number % place
        current = number // place % 10
        higher = number // (place * 10)
        total += higher * place
        if current > digit:
            total += place
        elif current == digit:
            total += lower + 1
        place *= 10
    return total


def fixed_points(digit: int, upper: int = 10 ** 11) -> list[int]:
    """Find f(n, digit) == n, pruning intervals by monotonicity of f."""
    answers = []
    stack = [(0, upper)]
    while stack:
        low, high = stack.pop()
        at_low = digit_count(low, digit)
        at_high = digit_count(high, digit)
        if at_low > high or at_high < low:
            continue
        if high - low <= 1_000:
            answers.extend(
                number
                for number in range(low, high + 1)
                if digit_count(number, digit) == number
            )
            continue
        middle = (low + high) // 2
        stack.append((low, middle))
        stack.append((middle + 1, high))
    return answers


def sum_fixed_points() -> int:
    return sum(sum(fixed_points(digit)) for digit in range(1, 10))


if __name__ == "__main__":
    print(sum_fixed_points())
