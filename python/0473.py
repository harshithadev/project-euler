"""
Project Euler Problem 473: Phigital Number Base
https://projecteuler.net/problem=473

Find the sum of positive integers below 10^10 with a finite phigital
representation containing no adjacent ones.

Answer: 35856681704365
"""

from decimal import Decimal, getcontext
from math import ceil, log


def fibonacci(count):
    values = [0, 1]
    while len(values) <= count:
        values.append(values[-1] + values[-2])
    return values


def phigital_sum(limit):
    getcontext().prec = 20
    phi = (Decimal(1) + Decimal(5).sqrt()) / 2
    power_limit = ceil(log(limit, float(phi)))
    fib = fibonacci(power_limit + 50)
    possible = []
    for exponent in range(1, power_limit + 1):
        if exponent % 2 == 0:
            value = Decimal(fib[exponent] + fib[exponent + 1]) * phi
            value += fib[exponent - 1] - fib[exponent + 2]
        else:
            value = Decimal(fib[exponent] - fib[exponent + 1]) * phi
            value += fib[exponent - 1] + fib[exponent + 2]
        if value < limit:
            possible.append(value)

    principal = [1, 2]
    derived = set()
    states = [[Decimal(2), [1, 0]]]
    queue = [[Decimal(2), [1, 0]]]
    for first in range(1, len(possible) - 2):
        for second in range(first + 2, len(possible)):
            value = possible[first] + possible[second]
            if value < limit and round(value, 1) == value:
                principal.append(value)
                state = [value, [first, second]]
                states.append(state)
                queue.append(state)

    queue.sort()
    position = 0
    previous_two = 0
    previous = 1
    while queue:
        current = sum(principal) + sum(derived)
        if (
            round(current, 1)
            == round(previous, 1)
            == round(previous_two, 1)
        ):
            return int(current)
        previous_two, previous = previous, current
        position += 1
        value, indices = queue.pop(0)
        if value > limit / 2:
            break
        for other, other_indices in states[position:]:
            combined = value + other
            if combined >= limit:
                continue
            separation = min(
                abs(first - second)
                for first in indices
                for second in other_indices
            )
            if separation >= 2:
                state = [combined, indices + other_indices]
                queue.append(state)
                states.append(state)
                derived.add(int(combined))
    return int(sum(principal) + sum(derived))


if __name__ == "__main__":
    print(phigital_sum(10**10))
