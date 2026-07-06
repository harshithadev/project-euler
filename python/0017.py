"""
Project Euler Problem 17: Number Letter Counts
https://projecteuler.net/problem=17

If all the numbers from 1 to 1000 were written out in words (British usage,
with "and"), how many letters would be used in total?

Answer: 21124
"""

ONES = ["", "one", "two", "three", "four", "five", "six", "seven", "eight",
        "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen",
        "sixteen", "seventeen", "eighteen", "nineteen"]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy",
        "eighty", "ninety"]


def spell(n: int) -> str:
    if n == 1000:
        return "onethousand"
    parts = []
    if n >= 100:
        parts.append(ONES[n // 100] + "hundred")
        n %= 100
        if n:
            parts.append("and")
    if n >= 20:
        parts.append(TENS[n // 10])
        n %= 10
    if n:
        parts.append(ONES[n])
    return "".join(parts)


def letter_count(limit: int) -> int:
    return sum(len(spell(n)) for n in range(1, limit + 1))


if __name__ == "__main__":
    print(letter_count(1000))
