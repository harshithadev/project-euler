"""
Project Euler Problem 507: Shortest Lattice Vector
https://projecteuler.net/problem=507

Find the sum of S(n) for 1 <= n <= 20000000.

Answer: 316558047002627270
"""

from numba import njit


@njit
def shortest(a1, a2, a3, b1, b2, b3):
    if (a1 | a2 | a3) == 0:
        return abs(b1) + abs(b2) + abs(b3)
    if (b1 | b2 | b3) == 0:
        return abs(a1) + abs(a2) + abs(a3)
    while True:
        first_norm = abs(a1) + abs(a2) + abs(a3)
        second_norm = abs(b1) + abs(b2) + abs(b3)
        if second_norm < first_norm:
            a1, b1 = b1, a1
            a2, b2 = b2, a2
            a3, b3 = b3, a3
            first_norm, second_norm = second_norm, first_norm
        best_multiplier = 0
        best_norm = second_norm
        if a1:
            quotient = b1 // a1
            for multiplier in (quotient, quotient + 1):
                norm = (
                    abs(float(b1) - float(multiplier) * float(a1))
                    + abs(float(b2) - float(multiplier) * float(a2))
                    + abs(float(b3) - float(multiplier) * float(a3))
                )
                if norm < best_norm:
                    best_norm = norm
                    best_multiplier = multiplier
        if a2:
            quotient = b2 // a2
            for multiplier in (quotient, quotient + 1):
                norm = (
                    abs(float(b1) - float(multiplier) * float(a1))
                    + abs(float(b2) - float(multiplier) * float(a2))
                    + abs(float(b3) - float(multiplier) * float(a3))
                )
                if norm < best_norm:
                    best_norm = norm
                    best_multiplier = multiplier
        if a3:
            quotient = b3 // a3
            for multiplier in (quotient, quotient + 1):
                norm = (
                    abs(float(b1) - float(multiplier) * float(a1))
                    + abs(float(b2) - float(multiplier) * float(a2))
                    + abs(float(b3) - float(multiplier) * float(a3))
                )
                if norm < best_norm:
                    best_norm = norm
                    best_multiplier = multiplier
        if best_norm >= second_norm:
            second_norm = abs(b1) + abs(b2) + abs(b3)
            if second_norm and second_norm < first_norm:
                return second_norm
            return first_norm
        b1 -= best_multiplier * a1
        b2 -= best_multiplier * a2
        b3 -= best_multiplier * a3


@njit
def lattice_sum(limit):
    modulus = 10_000_000
    previous_two, previous, current = 1, 0, 0
    values = [0] * 12
    position = total = 0
    for _ in range(limit * 12):
        values[position] = current
        position += 1
        if position == 12:
            total += shortest(
                values[0] - values[1],
                values[2] + values[3],
                values[4] * values[5],
                values[6] - values[7],
                values[8] + values[9],
                values[10] * values[11],
            )
            position = 0
        next_value = previous_two + previous + current
        if next_value >= modulus:
            next_value -= modulus
            if next_value >= modulus:
                next_value -= modulus
        previous_two, previous, current = previous, current, next_value
    return total


if __name__ == "__main__":
    assert lattice_sum(1) == 32
    assert lattice_sum(10) == 130762273722
    print(lattice_sum(20_000_000))
