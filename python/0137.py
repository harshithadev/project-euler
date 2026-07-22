"""
Project Euler Problem 137: Fibonacci Golden Nuggets
https://projecteuler.net/problem=137

Find the fifteenth positive integer value of the Fibonacci generating
function obtained at a rational argument.

Answer: 1120149658760
"""


def fibonacci_golden_nugget(index: int) -> int:
    """The rationality condition reduces to a Pell equation.  Its positive
    nugget branch obeys a_n = 7*a_(n-1)-a_(n-2)+1."""
    if index == 1:
        return 2
    previous, current = 2, 15
    for _ in range(2, index):
        previous, current = current, 7 * current - previous + 1
    return current


if __name__ == "__main__":
    print(fibonacci_golden_nugget(15))
