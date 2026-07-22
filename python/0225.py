"""
Project Euler Problem 225: Tribonacci Non-divisors
https://projecteuler.net/problem=225

Find the 124th odd number that divides no Tribonacci term.

Answer: 2009
"""


def is_tribonacci_non_divisor(modulus: int) -> bool:
    state = (1 % modulus, 1 % modulus, 1 % modulus)
    initial = state
    while True:
        next_value = sum(state) % modulus
        if next_value == 0:
            return False
        state = (state[1], state[2], next_value)
        if state == initial:
            return True


def tribonacci_non_divisor(index: int) -> int:
    found = 0
    candidate = 1
    while found < index:
        candidate += 2
        if is_tribonacci_non_divisor(candidate):
            found += 1
    return candidate


if __name__ == "__main__":
    print(tribonacci_non_divisor(124))
