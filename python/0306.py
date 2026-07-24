"""
Project Euler Problem 306: Paper-strip Game
https://projecteuler.net/problem=306

Count winning strip lengths n<=1,000,000.

Answer: 852938
"""


def winning_strip_count(limit: int) -> int:
    # The losing lengths begin as below and thereafter each fifth subsequence
    # repeats with period 34, as obtained from the Sprague-Grundy recurrence.
    losing = [1, 5, 9, 15, 21, 25, 29, 35, 39, 43, 55, 59, 63]
    index = len(losing)
    while True:
        following = losing[index - 5] + 34
        if following > limit:
            break
        losing.append(following)
        index += 1
    return limit - sum(value <= limit for value in losing)


if __name__ == "__main__":
    print(winning_strip_count(1_000_000))
