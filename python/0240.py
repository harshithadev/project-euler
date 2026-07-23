"""
Project Euler Problem 240: Top Dice
https://projecteuler.net/problem=240

Count rolls of twenty 12-sided dice for which the top ten dice sum to 70.

Answer: 7448717393364181966
"""
from functools import cache
from math import comb


def top_dice_rolls(dice: int, sides: int, top_dice: int, target_sum: int) -> int:
    @cache
    def count(
        face: int, remaining_dice: int, remaining_top: int, remaining_sum: int
    ) -> int:
        if face == 0:
            return int(remaining_dice == remaining_top == remaining_sum == 0)

        total = 0
        for occurrences in range(remaining_dice + 1):
            top_occurrences = min(occurrences, remaining_top)
            contribution = face * top_occurrences
            if contribution <= remaining_sum:
                total += comb(remaining_dice, occurrences) * count(
                    face - 1,
                    remaining_dice - occurrences,
                    remaining_top - top_occurrences,
                    remaining_sum - contribution,
                )
        return total

    return count(sides, dice, top_dice, target_sum)


if __name__ == "__main__":
    print(top_dice_rolls(20, 12, 10, 70))
