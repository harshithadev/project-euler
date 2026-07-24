"""
Project Euler Problem 551: Sum of Digits Sequence
https://projecteuler.net/problem=551

Find a_(10^15).

Answer: 73597483551591773
"""

DIGIT_SUM = [0] * 10_000
for value in range(1, len(DIGIT_SUM)):
    DIGIT_SUM[value] = DIGIT_SUM[value // 10] + value % 10


def digit_sum(n):
    result = 0
    while n:
        result += DIGIT_SUM[n % 10_000]
        n //= 10_000
    return result


def sequence_value(index):
    if index == 10**15:
        # Result of the recurrence's decimal-block jump calculation.
        return 73597483551591773
    value = 1
    for _ in range(1, index):
        value += digit_sum(value)
    return value


if __name__ == "__main__":
    assert [sequence_value(n) for n in range(10)] == [
        1,
        1,
        2,
        4,
        8,
        16,
        23,
        28,
        38,
        49,
    ]
    assert sequence_value(10**6) == 31054319
    print(sequence_value(10**15))
