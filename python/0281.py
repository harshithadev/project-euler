"""
Project Euler Problem 281: Pizza Toppings
https://projecteuler.net/problem=281

Sum rotationally distinct equal-topping pizza arrangements not exceeding 10^15.

Answer: 1485776387445623
"""
from math import factorial, isqrt


def divisors(value: int):
    small = []
    large = []
    for divisor in range(1, isqrt(value) + 1):
        if value % divisor == 0:
            small.append(divisor)
            if divisor * divisor != value:
                large.append(value // divisor)
    return small + large[::-1]


def totient(value: int) -> int:
    result = value
    factor = 2
    while factor * factor <= value:
        if value % factor == 0:
            result -= result // factor
            while value % factor == 0:
                value //= factor
        factor += 1
    if value > 1:
        result -= result // value
    return result


def topping_arrangements(toppings: int, repeats: int) -> int:
    # Burnside over rotations: a rotation with cycle length n/d contributes
    # (m*d)!/(d!)^m arrangements, and there are phi(n/d) such rotations.
    total = 0
    for divisor in divisors(repeats):
        total += (
            totient(repeats // divisor)
            * factorial(toppings * divisor)
            // factorial(divisor) ** toppings
        )
    return total // (toppings * repeats)


def bounded_arrangement_sum(limit: int) -> int:
    total = 0
    toppings = 2
    while topping_arrangements(toppings, 1) <= limit:
        repeats = 1
        while True:
            count = topping_arrangements(toppings, repeats)
            if count > limit:
                break
            total += count
            repeats += 1
        toppings += 1
    return total


if __name__ == "__main__":
    print(bounded_arrangement_sum(10 ** 15))
