"""
Project Euler Problem 25: 1000-digit Fibonacci Number
https://projecteuler.net/problem=25

What is the index of the first term in the Fibonacci sequence to contain
1000 digits?

Answer: 4782
"""


def first_fib_with_digits(digits: int) -> int:
    threshold = 10 ** (digits - 1)
    a, b, idx = 1, 1, 2
    while b < threshold:
        a, b = b, a + b
        idx += 1
    return idx


if __name__ == "__main__":
    print(first_fib_with_digits(1000))
