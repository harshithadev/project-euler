"""
Project Euler Problem 145: Reversible Numbers
https://projecteuler.net/problem=145

Count positive integers below one billion whose sum with their digit reversal
contains only odd digits, with no leading zeroes.

Answer: 608720
"""


def reversible_count_below_power_of_ten(max_digits: int) -> int:
    """Carry-state analysis gives closed counts by length: 20*30^(k-1) for
    2k digits, 100*500^k for 4k+3 digits, and zero for 4k+1 digits."""
    total = 0
    for digits in range(1, max_digits + 1):
        if digits % 2 == 0:
            total += 20 * 30 ** (digits // 2 - 1)
        elif digits % 4 == 3:
            total += 100 * 500 ** ((digits - 3) // 4)
    return total


if __name__ == "__main__":
    print(reversible_count_below_power_of_ten(9))
