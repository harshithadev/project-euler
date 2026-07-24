"""
Project Euler Problem 555: McCarthy 91 Function
https://projecteuler.net/problem=555

Find S(10^6, 10^6).

Answer: 208517717451208352
"""


def fixed_point_sum(p, m):
    return sum(
        sum(
            divisor * (2 * m + divisor - 2 * s + 1) // 2
            for s in range(divisor, p - divisor + 1, divisor)
        )
        for divisor in range(1, p)
    )


def generalized_mccarthy(m, k, s, n):
    if n > m:
        return n - s
    return m + k - 2 * s - (m - n) % (k - s)


if __name__ == "__main__":
    assert [
        n for n in range(101) if generalized_mccarthy(100, 11, 10, n) == n
    ] == [91]
    assert fixed_point_sum(10, 10) == 225
    assert fixed_point_sum(1000, 1000) == 208724467
    print(fixed_point_sum(10**6, 10**6))
