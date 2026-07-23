"""
Project Euler Problem 232: The Race
https://projecteuler.net/problem=232

Find Player 2's optimal probability of winning a race to 100 points.

Answer: 0.83648556
"""


def second_player_win_probability(target: int) -> float:
    before_first = [[0.0] * target for _ in range(target + 1)]
    before_second = [[0.0] * target for _ in range(target + 1)]

    for first_score in range(target - 1, -1, -1):
        for second_score in range(target - 1, -1, -1):
            fixed_part = 0.5 * before_second[first_score + 1][second_score]
            best = 0.0
            tosses = 1
            while 2 ** (tosses - 1) < 2 * target:
                success_probability = 2.0 ** (-tosses)
                gain = 2 ** (tosses - 1)
                after_success = (
                    1.0
                    if second_score + gain >= target
                    else before_first[first_score][second_score + gain]
                )
                candidate = (
                    2 * fixed_part + success_probability * after_success
                ) / (1 + success_probability)
                best = max(best, candidate)
                tosses += 1

            before_first[first_score][second_score] = best
            before_second[first_score][second_score] = 2 * (best - fixed_part)

    return before_first[0][0]


if __name__ == "__main__":
    print(f"{second_player_win_probability(100):.8f}")
