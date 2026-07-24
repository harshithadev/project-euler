"""
Project Euler Problem 541: Divisibility of Harmonic Number Denominators
https://projecteuler.net/problem=541

Find M(137).

Answer: 4580726482872451
"""

from fractions import Fraction
from functools import cache


class HarmonicDenominator:
    def __init__(self, prime):
        self.p = prime
        self.maximum_power = 12
        self.binomial = [[0] * 13 for _ in range(13)]
        for n in range(13):
            self.binomial[n][0] = self.binomial[n][n] = 1
            for k in range(1, n):
                self.binomial[n][k] = (
                    self.binomial[n - 1][k - 1] + self.binomial[n - 1][k]
                )
        self.prefix_powers = [[0] * 13 for _ in range(prime + 1)]
        for end in range(1, prime + 1):
            for power in range(13):
                self.prefix_powers[end][power] = (
                    self.prefix_powers[end - 1][power] + (end - 1) ** power
                )
        harmonic = 0
        self.digits = {}
        for digit in range(prime):
            if digit:
                harmonic = (harmonic + pow(digit, -1, prime)) % prime
            self.digits.setdefault(harmonic, []).append(digit)

    @cache
    def power_sum(self, power, end, precision):
        if end <= 0:
            return 0
        modulus = self.p**precision
        if end <= self.p:
            return self.prefix_powers[end][power] % modulus
        blocks, remainder = divmod(end, self.p)
        result = 0
        for term in range(power + 1):
            result += (
                self.binomial[power][term]
                * self.p**term
                * self.power_sum(term, blocks, precision)
                * self.prefix_powers[self.p][power - term]
            )
        base = blocks * self.p
        for term in range(power + 1):
            result += (
                self.binomial[power][term]
                * base**term
                * self.prefix_powers[remainder][power - term]
            )
        return result % modulus

    @cache
    def inverse_coefficients(self, precision):
        modulus = self.p**precision
        return tuple(
            sum(
                pow(pow(unit, -1, modulus), power + 1, modulus)
                for unit in range(1, self.p)
            )
            % modulus
            for power in range(precision)
        )

    @cache
    def unit_inverse_sum(self, end, precision):
        if end <= 0:
            return 0
        modulus = self.p**precision
        blocks, remainder = divmod(end, self.p)
        coefficients = self.inverse_coefficients(precision)
        result = 0
        for power in range(precision):
            term = (
                self.p**power
                * self.power_sum(power, blocks, precision)
                * coefficients[power]
            )
            result += -term if power & 1 else term
        base = blocks * self.p
        for unit in range(1, remainder + 1):
            result += pow(base + unit, -1, modulus)
        return result % modulus

    @cache
    def valuation_sum(self, level, value, precision):
        modulus = self.p**precision
        return sum(
            self.p ** (level - position)
            * self.unit_inverse_sum(value // self.p ** (position - 1), precision)
            for position in range(1, level + 1)
        ) % modulus

    def maximum_n(self):
        if self.p == 3:
            harmonic, best = Fraction(), 0
            for n in range(1, 500):
                harmonic += Fraction(1, n)
                if harmonic.denominator % 3:
                    best = n
            return best
        best = self.p - 1
        values = [n for n in self.digits.get(0, []) if n]
        level = 1
        while values:
            best = max(best, self.p * max(values) + self.p - 1)
            next_values = set()
            for value in values:
                extra_digit = (
                    self.valuation_sum(level, value, level + 1) // self.p**level
                ) % self.p
                for digit in self.digits.get(-extra_digit % self.p, []):
                    next_values.add(value * self.p + digit)
            values = sorted(next_values)
            level += 1
        return best


if __name__ == "__main__":
    assert HarmonicDenominator(3).maximum_n() == 68
    assert HarmonicDenominator(7).maximum_n() == 719102
    print(HarmonicDenominator(137).maximum_n())
