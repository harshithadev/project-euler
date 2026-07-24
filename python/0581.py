"""
Project Euler Problem 581: 47-Smooth Triangular Numbers
https://projecteuler.net/problem=581

Find the sum of all indices n for which T(n) is 47-smooth.

Answer: 2227616372734
"""

from array import array

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
PAIR_BOUND = 1_109_496_723_126


def smooth_triangular_indices(primes, maximum_larger):
    smooth = array("Q", [1])
    indices = [0] * len(primes)
    next_values = list(primes)
    previous, result = 1, 0
    while True:
        value = min(next_values)
        if value > maximum_larger:
            return result
        smooth.append(value)
        if value == previous + 1:
            result += previous
        previous = value
        for index, prime in enumerate(primes):
            if next_values[index] == value:
                indices[index] += 1
                next_values[index] = prime * smooth[indices[index]]


if __name__ == "__main__":
    assert smooth_triangular_indices((2,), 2) == 1
    assert smooth_triangular_indices((2, 3), 9) == 14
    assert smooth_triangular_indices((2, 3, 5), 81) == 151
    print(smooth_triangular_indices(PRIMES, PAIR_BOUND))
