"""
Project Euler Problem 277: A Modified Collatz Sequence
https://projecteuler.net/problem=277

Find the least integer above 10^15 having the specified sequence prefix.

Answer: 1125977393124310
"""


SEQUENCE = "UDDDUdddDDUDDddDdDddDDUDDdUUDd"


def has_prefix(value: int, sequence: str) -> bool:
    for operation in sequence:
        remainder = value % 3
        if remainder == 0:
            if operation != "D":
                return False
            value //= 3
        elif remainder == 1:
            if operation != "U":
                return False
            value = (4 * value + 2) // 3
        else:
            if operation != "d":
                return False
            value = (2 * value - 1) // 3
    return True


def least_with_prefix(lower_bound: int, sequence: str) -> int:
    # After k symbols, all solutions occupy one residue class modulo 3^k.
    # Determine that residue one symbol at a time.
    candidate = lower_bound
    step = 1
    for length in range(1, len(sequence) + 1):
        while not has_prefix(candidate, sequence[:length]):
            candidate += step
        step *= 3
    return candidate


if __name__ == "__main__":
    print(least_with_prefix(10 ** 15 + 1, SEQUENCE))
