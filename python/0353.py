"""
Project Euler Problem 353: Risky Moon
https://projecteuler.net/problem=353

Sum M(2^n-1) for 1 <= n <= 15.

Answer: 1.2759860331
"""

from heapq import heappop, heappush
from math import acos, isqrt, pi


def smallest_prime_factors(limit: int) -> list[int]:
    factors = list(range(limit + 1))
    factors[1] = 1
    for prime in range(2, isqrt(limit) + 1):
        if factors[prime] == prime:
            for multiple in range(
                    prime * prime, limit + 1, prime):
                if factors[multiple] == multiple:
                    factors[multiple] = prime
    return factors


def gaussian_multiply(
        first: tuple[int, int],
        second: tuple[int, int]) -> tuple[int, int]:
    a, b = first
    c, d = second
    return a * c - b * d, a * d + b * c


class SphereHelpers:
    def __init__(self, limit: int) -> None:
        self.factors = smallest_prime_factors(limit)
        self.factor_cache: list[
            list[tuple[int, int]] | None
        ] = [None] * (limit + 1)
        self.factor_cache[0] = self.factor_cache[1] = []
        self.prime_squares: dict[int, tuple[int, int]] = {}
        for prime in range(5, limit + 1, 4):
            if self.factors[prime] != prime:
                continue
            for first in range(1, isqrt(prime) + 1):
                second = isqrt(prime - first * first)
                if first * first + second * second == prime:
                    self.prime_squares[prime] = (first, second)
                    break

    def factorization(self, number: int) -> list[tuple[int, int]]:
        cached = self.factor_cache[number]
        if cached is not None:
            return cached
        result = []
        value = number
        while value > 1:
            prime = self.factors[value]
            exponent = 0
            while value % prime == 0:
                value //= prime
                exponent += 1
            result.append((prime, exponent))
        self.factor_cache[number] = result
        return result

    def square_pairs(
            self, factors: dict[int, int]) -> list[tuple[int, int]]:
        """Enumerate canonical x>=y>=0 with x^2+y^2 represented."""
        scalar = 1
        two_exponent = factors.get(2, 0)
        scalar *= 2 ** (two_exponent // 2)
        pairs = [(1, 0)]

        for prime, exponent in factors.items():
            if prime == 2:
                continue
            if prime % 4 == 3:
                if exponent % 2:
                    return []
                scalar *= prime ** (exponent // 2)
                continue

            generator = self.prime_squares[prime]
            conjugate = generator[0], -generator[1]
            powers = [(1, 0)]
            conjugate_powers = [(1, 0)]
            for _ in range(exponent):
                powers.append(gaussian_multiply(
                    powers[-1], generator
                ))
                conjugate_powers.append(gaussian_multiply(
                    conjugate_powers[-1], conjugate
                ))
            prime_pairs = [
                gaussian_multiply(
                    powers[split],
                    conjugate_powers[exponent - split],
                )
                for split in range(exponent + 1)
            ]
            pairs = [
                gaussian_multiply(pair, prime_pair)
                for pair in pairs for prime_pair in prime_pairs
            ]

        if two_exponent % 2:
            pairs = [
                gaussian_multiply(pair, (1, 1))
                for pair in pairs
            ]
        result = set()
        for first, second in pairs:
            first *= scalar
            second *= scalar
            first, second = abs(first), abs(second)
            result.add((
                max(first, second), min(first, second)
            ))
        return list(result)


def northern_stations(
        radius: int,
        helpers: SphereHelpers
) -> tuple[list[int], list[int], list[int], int]:
    xs: list[int] = []
    ys: list[int] = []
    zs: list[int] = []
    north = -1

    for z in range(radius + 1):
        norm = radius * radius - z * z
        if norm == 0:
            xs.append(0)
            ys.append(0)
            zs.append(z)
            north = len(xs) - 1
            continue
        factors: dict[int, int] = {}
        for factor, exponent in (
            helpers.factorization(radius - z)
            + helpers.factorization(radius + z)
        ):
            factors[factor] = factors.get(factor, 0) + exponent

        for first, second in helpers.square_pairs(factors):
            first_signs = (first,) if first == 0 else (first, -first)
            second_signs = (
                (second,) if second == 0
                else (second, -second)
            )
            for x in first_signs:
                for y in second_signs:
                    xs.append(x)
                    ys.append(y)
                    zs.append(z)
                    if first != second:
                        xs.append(y)
                        ys.append(x)
                        zs.append(z)
    return xs, ys, zs, north


def minimum_risk(radius: int, helpers: SphereHelpers,
                 neighborhood: int) -> float:
    xs, ys, zs, north = northern_stations(radius, helpers)
    cell_map: dict[tuple[int, int, int], list[int]] = {}
    for index, (x, y, z) in enumerate(zip(xs, ys, zs)):
        key = (
            x // neighborhood,
            y // neighborhood,
            z // neighborhood,
        )
        cell_map.setdefault(key, []).append(index)

    radius_squared = radius * radius
    reflected_risk = []
    for z in range(radius + 1):
        cosine = 1.0 - 2.0 * z * z / radius_squared
        angle_fraction = acos(max(-1.0, cosine)) / pi
        reflected_risk.append(angle_fraction ** 2)

    distances = [float("inf")] * len(xs)
    distances[north] = 0.0
    pending = [(0.0, north)]
    best = 0.5
    while pending:
        distance, station = heappop(pending)
        if distance != distances[station]:
            continue
        if 2 * distance >= best:
            break
        best = min(
            best,
            2 * distance + reflected_risk[zs[station]],
        )

        x, y, z = xs[station], ys[station], zs[station]
        cell = (
            x // neighborhood,
            y // neighborhood,
            z // neighborhood,
        )
        for dx_cell in (-1, 0, 1):
            for dy_cell in (-1, 0, 1):
                for dz_cell in (-1, 0, 1):
                    candidates = cell_map.get((
                        cell[0] + dx_cell,
                        cell[1] + dy_cell,
                        cell[2] + dz_cell,
                    ), ())
                    for other in candidates:
                        if other == station:
                            continue
                        dx = xs[other] - x
                        dy = ys[other] - y
                        dz = zs[other] - z
                        if max(abs(dx), abs(dy), abs(dz)) > neighborhood:
                            continue
                        dot_product = (
                            x * xs[other]
                            + y * ys[other]
                            + z * zs[other]
                        )
                        cosine = max(
                            -1.0,
                            min(1.0, dot_product / radius_squared),
                        )
                        edge = (acos(cosine) / pi) ** 2
                        candidate = distance + edge
                        if candidate < distances[other] - 1e-15:
                            distances[other] = candidate
                            heappush(pending, (candidate, other))
    return best


def risky_moon_sum(last_exponent: int) -> float:
    maximum_radius = (1 << last_exponent) - 1
    helpers = SphereHelpers(2 * maximum_radius)
    total = 0.0
    for exponent in range(1, last_exponent + 1):
        radius = (1 << exponent) - 1
        if radius <= 512:
            neighborhood = 2 * radius
        elif radius < 8191:
            neighborhood = 256
        else:
            neighborhood = 512
        total += minimum_risk(radius, helpers, neighborhood)
    return total


if __name__ == "__main__":
    print(f"{risky_moon_sum(15):.10f}")
