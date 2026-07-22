"""
Project Euler Problem 140: Modified Fibonacci Golden Nuggets
https://projecteuler.net/problem=140

Find the sum of the first thirty positive integer values of the modified
Fibonacci generating function obtained at rational arguments.

Answer: 5673835352990
"""


def modified_golden_nugget_sum(count: int) -> int:
    """The discriminant condition is a generalized Pell equation.  Its two
    positive branches begin 2,21 and 5,42 and each obeys a_n=7a_(n-1)-a_(n-2)+7."""
    nuggets = []
    branch_length = (count + 1) // 2
    for previous, current in ((2, 21), (5, 42)):
        branch = [previous, current]
        while len(branch) < branch_length:
            previous, current = current, 7 * current - previous + 7
            branch.append(current)
        nuggets.extend(branch)
    return sum(sorted(nuggets)[:count])


if __name__ == "__main__":
    print(modified_golden_nugget_sum(30))
