"""
Project Euler Problem 92: Square Digit Chains
https://projecteuler.net/problem=92

How many starting numbers below ten million eventually reach 89 when each
term is replaced by the sum of the squares of its digits?

Answer: 8581146
"""


def square_digit_chain_count(digits: int) -> int:
    """Use digit DP to count how many fixed-width strings produce each first
    digit-square sum, then resolve only those O(81*digits) small sums."""
    frequencies = [1]
    for _ in range(digits):
        updated = [0] * (len(frequencies) + 81)
        for total, count in enumerate(frequencies):
            for digit in range(10):
                updated[total + digit * digit] += count
        frequencies = updated

    def ends_at_89(number: int) -> bool:
        while number not in (0, 1, 89):
            number = sum(int(digit) ** 2 for digit in str(number))
        return number == 89

    return sum(count for total, count in enumerate(frequencies) if ends_at_89(total))


if __name__ == "__main__":
    print(square_digit_chain_count(7))
