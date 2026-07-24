"""
Project Euler Problem 384: Rudin-Shapiro Sequence
https://projecteuler.net/problem=384

Sum GF(t) for 2 <= t <= 45.

Answer: 3354706415856332783
"""


def occurrence_index(target: int, occurrence: int) -> int:
    if target == 1:
        return 0
    power = 1 << (target.bit_length() - 1)
    difference = target - power
    if difference == 0:
        if occurrence <= target // 2:
            return (
                target * target // 4
                + occurrence_index(target // 2, occurrence)
            )
        return (
            target * target // 2
            + occurrence_index(
                target, occurrence - target // 2
            )
        )
    if occurrence > power:
        return (
            power * power
            + occurrence_index(
                2 * power - difference, occurrence - power
            )
        )
    if occurrence > power - difference:
        return (
            power * power
            + occurrence_index(
                difference, occurrence + difference - power
            )
        )
    if occurrence <= difference:
        return (
            power * power // 2
            + occurrence_index(difference, occurrence)
        )
    return (
        power * power // 2
        + occurrence_index(
            2 * power - target, occurrence
        )
    )


def rudin_shapiro_fibonacci_sum() -> int:
    fibonacci = [1, 1]
    while len(fibonacci) <= 45:
        fibonacci.append(fibonacci[-1] + fibonacci[-2])
    return sum(
        occurrence_index(
            fibonacci[index], fibonacci[index - 1]
        )
        for index in range(2, 46)
    )


if __name__ == "__main__":
    print(rudin_shapiro_fibonacci_sum())
