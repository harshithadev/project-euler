"""
Project Euler Problem 348: Sum of a Square and a Cube
https://projecteuler.net/problem=348

Sum the five smallest palindromes having exactly four representations.

Answer: 1004195061
"""

from math import isqrt


def palindrome(prefix: int, odd_digits: bool) -> int:
    tail = str(prefix)
    if odd_digits:
        tail = tail[:-1]
    return int(str(prefix) + tail[::-1])


def qualifying_palindromes(count: int) -> list[int]:
    found = []
    cubes = []
    next_cube_base = 2
    digits = 1

    while len(found) < count:
        half_digits = (digits + 1) // 2
        start = 1 if half_digits == 1 else 10 ** (half_digits - 1)
        stop = 10 ** half_digits
        for prefix in range(start, stop):
            value = palindrome(prefix, digits % 2 == 1)
            while next_cube_base ** 3 <= value - 4:
                cubes.append(next_cube_base ** 3)
                next_cube_base += 1

            representations = 0
            for cube in cubes:
                remainder = value - cube
                if remainder < 4:
                    break
                root = isqrt(remainder)
                if root * root == remainder:
                    representations += 1
                    if representations > 4:
                        break
            if representations == 4:
                found.append(value)
                if len(found) == count:
                    return found
        digits += 1
    return found


if __name__ == "__main__":
    print(sum(qualifying_palindromes(5)))
