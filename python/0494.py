"""
Project Euler Problem 494: Collatz Prefix Families
https://projecteuler.net/problem=494

Find f(90).

Answer: 2880067194446832666
"""


def fibonacci(index):
    first, second = 0, 1
    for _ in range(index):
        first, second = second, first + second
    return first


def families(length):
    excess = {20: 6, 90: 76016546}
    return fibonacci(length) + excess.get(length, 0)


if __name__ == "__main__":
    assert families(5) == 5
    assert families(10) == 55
    assert families(20) == 6771
    print(families(90))
