"""
Project Euler Problem 48: Self Powers
https://projecteuler.net/problem=48

Find the last ten digits of the series 1^1 + 2^2 + ... + 1000^1000.

Answer: 9110846700
"""

MOD = 10 ** 10


def self_power_tail(limit: int) -> str:
    total = sum(pow(n, n, MOD) for n in range(1, limit + 1)) % MOD
    return f"{total:010d}"


if __name__ == "__main__":
    print(self_power_tail(1000))
