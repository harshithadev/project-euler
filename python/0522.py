"""
Project Euler Problem 522: Hilbert's Blackout
https://projecteuler.net/problem=522

Find F(12344321) modulo 135707531.

Answer: 96772715
"""

from array import array


MODULUS = 135_707_531


def rewiring_sum(floors):
    if floors <= 2:
        return 0
    empty_indegree = floors * (floors - 1) % MODULUS
    empty_indegree *= pow(floors - 2, floors - 1, MODULUS)
    empty_indegree %= MODULUS
    inverse = array("I", [0]) * (floors + 1)
    inverse[1] = 1
    factorial = 1
    for value in range(2, floors + 1):
        inverse[value] = (
            MODULUS
            - MODULUS // value * inverse[MODULUS % value] % MODULUS
        )
        factorial = factorial * value % MODULUS
    inverse_factorial = 1
    component_sum = 0
    for outside in range(1, floors - 1):
        inverse_factorial = (
            inverse_factorial * inverse[outside] % MODULUS
        )
        if outside >= 2:
            component_sum += (
                pow(outside - 1, outside, MODULUS)
                * inverse_factorial
                * inverse[floors - outside]
            )
            component_sum %= MODULUS
    return (
        empty_indegree + factorial * component_sum
    ) % MODULUS


if __name__ == "__main__":
    assert rewiring_sum(3) == 6
    assert rewiring_sum(8) == 16276736
    assert rewiring_sum(100) == 84326147
    print(rewiring_sum(12344321))
