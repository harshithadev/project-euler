"""
Project Euler Problem 312: Cyclic Paths on Sierpinski Graphs
https://projecteuler.net/problem=312

Compute C(C(C(10000))) modulo 13^8.

Answer: 324681947
"""


def cycle_count(order: int, modulus=None) -> int:
    if order <= 2:
        return 1
    if order == 3:
        return 8
    exponent = (3 ** (order - 2) - 3) // 2
    return 8 * pow(12, exponent, modulus) % modulus if modulus else 8 * 12 ** exponent


def nested_cycle_count() -> int:
    # The periods modulo 13^k are 6*13^(k-2).  Reduce the argument one
    # nesting level at a time, retaining the factor 6 required by each period.
    inner = 10_000 % (6 * 13 ** 2)
    middle = cycle_count(inner, 6 * 13 ** 4)
    outer = cycle_count(middle, 6 * 13 ** 6)
    return cycle_count(outer, 13 ** 8)


if __name__ == "__main__":
    print(nested_cycle_count())
