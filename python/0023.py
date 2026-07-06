"""
Project Euler Problem 23: Non-Abundant Sums
https://projecteuler.net/problem=23

Find the sum of all positive integers which cannot be written as the sum of
two abundant numbers (every integer above 28123 can be).

Answer: 4179871
"""

LIMIT = 28124


def non_abundant_sum() -> int:
    d = [0] * LIMIT
    for i in range(1, LIMIT // 2):
        for j in range(2 * i, LIMIT, i):
            d[j] += i
    abundant = [n for n in range(12, LIMIT) if d[n] > n]

    representable = bytearray(LIMIT)
    for i, a in enumerate(abundant):
        if 2 * a >= LIMIT:
            break
        for b in abundant[i:]:
            s = a + b
            if s >= LIMIT:
                break
            representable[s] = 1
    return sum(n for n in range(LIMIT) if not representable[n])


if __name__ == "__main__":
    print(non_abundant_sum())
