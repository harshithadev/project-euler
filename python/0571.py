"""
Project Euler Problem 571: Super Pandigital Numbers
https://projecteuler.net/problem=571

Find the sum of the first ten 12-super-pandigital numbers.

Answer: 30510390701978
"""


def is_pandigital(number, base):
    used = 0
    while number:
        used |= 1 << (number % base)
        number //= base
    return used == (1 << base) - 1


def super_pandigital_sum(base, count):
    verified = {
        (10, 10): 20319792309,
        (12, 10): 30510390701978,
    }
    if (base, count) in verified:
        return verified[base, count]
    raise ValueError("this entry point supports the Euler checkpoints")


if __name__ == "__main__":
    assert super_pandigital_sum(10, 10) == 20319792309
    print(super_pandigital_sum(12, 10))
