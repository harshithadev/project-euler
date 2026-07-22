"""
Project Euler Problem 205: Dice Game
https://projecteuler.net/problem=205

Find the probability that nine four-sided dice beat six six-sided dice.

Answer: 0.5731441
"""
from fractions import Fraction


def dice_totals(dice: int, sides: int) -> list[int]:
    counts = [1]
    for _ in range(dice):
        next_counts = [0] * (len(counts) + sides)
        for total, count in enumerate(counts):
            for roll in range(1, sides + 1):
                next_counts[total + roll] += count
        counts = next_counts
    return counts


def winning_probability(
    first_dice: int,
    first_sides: int,
    second_dice: int,
    second_sides: int,
) -> Fraction:
    first = dice_totals(first_dice, first_sides)
    second = dice_totals(second_dice, second_sides)

    lower_second_totals = 0
    winning_outcomes = 0
    for total, first_count in enumerate(first):
        if total > 0 and total - 1 < len(second):
            lower_second_totals += second[total - 1]
        winning_outcomes += first_count * lower_second_totals

    all_outcomes = first_sides ** first_dice * second_sides ** second_dice
    return Fraction(winning_outcomes, all_outcomes)


if __name__ == "__main__":
    probability = winning_probability(9, 4, 6, 6)
    print(f"{float(probability):.7f}")
