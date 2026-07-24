"""
Project Euler Problem 296: Angular Bisector and Tangent
https://projecteuler.net/problem=296

Count qualifying integer triangles with perimeter at most 100,000.

Answer: 1137208419
"""


def _floor_sum(count: int, modulus: int, multiplier: int) -> int:
    total = 0
    offset = 0
    while True:
        if multiplier >= modulus:
            total += (count - 1) * count * (multiplier // modulus) // 2
            multiplier %= modulus
        if offset >= modulus:
            total += count * (offset // modulus)
            offset %= modulus
        value = multiplier * count + offset
        if value < modulus:
            return total
        count = value // modulus
        offset = value % modulus
        modulus, multiplier = multiplier, modulus


def _mobius_divisors(limit: int):
    mobius = [0] * (limit + 1)
    mobius[1] = 1
    primes = []
    composite = bytearray(limit + 1)
    for value in range(2, limit + 1):
        if not composite[value]:
            primes.append(value)
            mobius[value] = -1
        for prime in primes:
            product = value * prime
            if product > limit:
                break
            composite[product] = 1
            if value % prime == 0:
                break
            mobius[product] = -mobius[value]

    divisors = [[] for _ in range(limit + 1)]
    for divisor in range(1, limit + 1):
        if mobius[divisor]:
            for multiple in range(divisor, limit + 1, divisor):
                divisors[multiple].append((divisor, mobius[divisor]))
    return divisors


def _coprime_count(bound: int, divisors) -> int:
    return sum(sign * (bound // divisor) for divisor, sign in divisors)


def _coprime_floor_sum(q: int, g: int, bound: int, divisors) -> int:
    total = 0
    for divisor, sign in divisors:
        terms = bound // divisor
        if terms:
            total += sign * _floor_sum(terms + 1, q // divisor, g)
    return total


def angular_bisector_triangle_count(limit: int) -> int:
    # The geometry gives BE=ac/(a+b).  Put a=gx, b=g(q-x), gcd(x,q)=1,
    # and c=kq; Mobius inversion evaluates the reduced-residue floor sums.
    maximum_q = limit // 3
    divisors_by_q = _mobius_divisors(maximum_q)
    total = 0
    for q in range(2, maximum_q + 1):
        maximum_g_plus_k = limit // q
        half = q // 2
        divisors = divisors_by_q[q]
        reduced_half = _coprime_count(half, divisors)
        for g in range(2, maximum_g_plus_k):
            minimum_k = max(1, 2 * g - maximum_g_plus_k)
            before = (minimum_k * q + g - 1) // g - 1
            if before >= half:
                continue
            reduced = reduced_half - _coprime_count(before, divisors)
            floors = (
                _coprime_floor_sum(q, g, half, divisors)
                - _coprime_floor_sum(q, g, before, divisors)
            )
            total += floors - (minimum_k - 1) * reduced
    return total


if __name__ == "__main__":
    print(angular_bisector_triangle_count(100_000))
