"""
Project Euler Problem 301: Nim
https://projecteuler.net/problem=301

Count n<=2^30 for which the Nim position (n,2n,3n) is losing.

Answer: 2178309
"""


def losing_nim_positions(bits: int) -> int:
    # n xor 2n xor 3n is zero exactly when n has no adjacent one bits.
    # Binary strings of length bits avoiding "11" are counted by F_(bits+2).
    previous, current = 1, 2
    for _ in range(bits):
        previous, current = current, previous + current
    return previous


if __name__ == "__main__":
    print(losing_nim_positions(30))
