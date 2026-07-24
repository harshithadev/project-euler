"""
Project Euler Problem 483: Repeated Permutation
https://projecteuler.net/problem=483

Find g(350), rounded to ten significant digits.

Answer: 4.993401567e22
"""

from math import gcd


def format_scientific(value):
    mantissa, exponent = f"{value:.9e}".split("e")
    return f"{mantissa}e{int(exponent)}"


def expected_order_squared(size):
    largest_prime = [0] * (size + 1)
    primes = []
    for prime in range(2, size + 1):
        if largest_prime[prime]:
            continue
        primes.append(prime)
        for multiple in range(prime, size + 1, prime):
            largest_prime[multiple] = prime
    lengths = [[] for _ in range(size + 1)]
    for length in range(2, size + 1):
        lengths[largest_prime[length]].append(length)

    states = [dict() for _ in range(size + 1)]
    factorial_inverse = 1.0
    states[0][1] = 1.0
    for fixed in range(1, size + 1):
        factorial_inverse /= fixed
        states[fixed][1] = factorial_inverse

    for prime in reversed(primes):
        for length in lengths[prime]:
            updated = [state.copy() for state in states]
            factors = []
            factor = 1.0
            for count in range(1, size // length + 1):
                factor /= length * count
                factors.append(factor)
            for used in range(size - length + 1):
                for current_lcm, weight in states[used].items():
                    new_lcm = current_lcm // gcd(current_lcm, length) * length
                    for count in range(1, (size - used) // length + 1):
                        target = updated[used + count * length]
                        target[new_lcm] = (
                            target.get(new_lcm, 0.0)
                            + weight * factors[count - 1]
                        )
            states = updated

        compressed_states = []
        for state in states:
            compressed = {}
            for current_lcm, weight in state.items():
                while current_lcm % prime == 0:
                    current_lcm //= prime
                    weight *= prime * prime
                compressed[current_lcm] = (
                    compressed.get(current_lcm, 0.0) + weight
                )
            compressed_states.append(compressed)
        states = compressed_states
    return sum(lcm * lcm * weight for lcm, weight in states[size].items())


if __name__ == "__main__":
    assert format_scientific(expected_order_squared(3)) == "5.166666667e0"
    assert format_scientific(expected_order_squared(5)) == "1.734166667e1"
    assert format_scientific(expected_order_squared(20)) == "5.106136147e3"
    print(format_scientific(expected_order_squared(350)))
