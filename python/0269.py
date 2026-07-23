"""
Project Euler Problem 269: Polynomials with at Least One Integer Root
https://projecteuler.net/problem=269

Count n <= 10^16 whose decimal digits, treated as polynomial coefficients,
give a polynomial with an integer root.

Answer: 1311109198529286
"""
from collections import defaultdict
from itertools import combinations


def simultaneous_root_count(roots: tuple[int, ...], length: int) -> int:
    # Process digits from constant term upward.  For root -k, carry c changes
    # to -(c+d)/k, which must be integral; the final carry must return to zero.
    zero = (0,) * len(roots)
    states = {zero: 1}
    for position in range(length):
        digit_start = 1 if position == 0 or position == length - 1 else 0
        next_states: dict[tuple[int, ...], int] = defaultdict(int)
        for carries, ways in states.items():
            for digit in range(digit_start, 10):
                new_carries = []
                for carry, root in zip(carries, roots):
                    value = carry + digit
                    if value % root:
                        break
                    new_carries.append(-(value // root))
                else:
                    next_states[tuple(new_carries)] += ways
        states = next_states
        if not states:
            return 0
    return states.get(zero, 0)


def polynomial_integer_root_count(maximum: int) -> int:
    # This solver handles the requested power-of-ten endpoint.  Multiples of
    # ten have root zero; all others can only have roots -1 through -9.
    digits = len(str(maximum)) - 1
    root_zero = maximum // 10
    negative_root_union = 0
    possible_roots = tuple(range(1, 10))
    for size in range(1, 10):
        sign = 1 if size % 2 else -1
        for roots in combinations(possible_roots, size):
            negative_root_union += sign * sum(
                simultaneous_root_count(roots, length)
                for length in range(1, digits + 1)
            )
    return root_zero + negative_root_union


if __name__ == "__main__":
    print(polynomial_integer_root_count(10 ** 16))
