"""
Project Euler Problem 325: Stone Game II
https://projecteuler.net/problem=325

Find S(10^16) modulo 7^10.

Answer: 54672965
"""

from math import isqrt


MODULUS = 7 ** 10


def _floor_phi(value: int) -> int:
    return (value + isqrt(5 * value * value)) // 2


def _floor_inverse_phi(value: int) -> int:
    return (isqrt(5 * value * value) - value) // 2


class _BeattySums:
    def __init__(self, modulus: int):
        self.modulus = modulus
        self.inverse_two = pow(2, -1, modulus)
        self.inverse_six = pow(6, -1, modulus)
        self.linear = {0: 0}
        self.squared = {0: 0}
        self.mixed = {0: 0}

    def triangular(self, value: int) -> int:
        return (
            value % self.modulus
            * ((value + 1) % self.modulus)
            * self.inverse_two
            % self.modulus
        )

    def square_sum(self, value: int) -> int:
        return (
            value % self.modulus
            * ((value + 1) % self.modulus)
            * ((2 * value + 1) % self.modulus)
            * self.inverse_six
            % self.modulus
        )

    def floor_sum(self, value: int) -> int:
        if value not in self.linear:
            lower = _floor_inverse_phi(value)
            result = (
                self.triangular(_floor_phi(value))
                - self.floor_sum(lower)
                - self.triangular(lower)
            )
            self.linear[value] = result % self.modulus
        return self.linear[value]

    def mixed_sum(self, value: int) -> int:
        if value not in self.mixed:
            lower = _floor_inverse_phi(value)
            result = self.square_sum(value)
            result += lower * self.triangular(value)
            result -= (
                self.square_floor_sum(lower) + self.floor_sum(lower)
            ) * self.inverse_two
            self.mixed[value] = result % self.modulus
        return self.mixed[value]

    def square_floor_sum(self, value: int) -> int:
        if value not in self.squared:
            lower = _floor_inverse_phi(value)
            result = self.square_sum(_floor_phi(value))
            result -= self.square_floor_sum(lower)
            result -= 2 * self.mixed_sum(lower)
            result -= self.square_sum(lower)
            self.squared[value] = result % self.modulus
        return self.squared[value]


def stone_game_sum(limit: int, modulus: int = MODULUS) -> int:
    sums = _BeattySums(modulus)
    split = _floor_inverse_phi(limit)

    floor_total = (
        sums.floor_sum(split) - sums.triangular(split)
    ) % modulus
    mixed_total = (
        sums.mixed_sum(split) - sums.square_sum(split)
    ) % modulus
    square_total = (
        sums.square_floor_sum(split)
        - 2 * sums.mixed_sum(split)
        + sums.square_sum(split)
    ) % modulus

    lower_part = (
        2 * mixed_total
        + (square_total + floor_total) * sums.inverse_two
    ) % modulus
    upper_count = (limit - split - 1) % modulus
    upper_difference = (
        limit * (limit + 1) - split * (split + 1)
    ) % modulus
    upper_part = (
        upper_count * upper_difference * sums.inverse_two
    ) % modulus
    return (lower_part + upper_part) % modulus


if __name__ == "__main__":
    print(stone_game_sum(10 ** 16))
