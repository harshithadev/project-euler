"""
Project Euler Problem 55: Lychrel Numbers
https://projecteuler.net/problem=55

How many numbers below ten thousand are Lychrel numbers (never form a
palindrome within fifty reverse-and-add iterations)?

Answer: 249
"""


def lychrel_count(limit: int) -> int:
    def is_lychrel(n: int) -> bool:
        for _ in range(50):
            n += int(str(n)[::-1])
            s = str(n)
            if s == s[::-1]:
                return False
        return True

    return sum(1 for n in range(1, limit) if is_lychrel(n))


if __name__ == "__main__":
    print(lychrel_count(10_000))
