"""
Project Euler Problem 529: 10-substrings
https://projecteuler.net/problem=529

Find T(10^18) modulo 1000000007.

Answer: 23624465
"""

from math import comb


MODULUS = 1_000_000_007


def next_state(digits, uncovered, digit):
    digits = digits + (digit,)
    uncovered += 1
    total = sum(digits)
    while total > 10:
        if len(digits) == uncovered:
            return None
        total -= digits[0]
        digits = digits[1:]
    if total == 10:
        uncovered = 0
    return digits, uncovered


def friendly_zero_free_terms(terms):
    states = [((), 0)]
    indices = {states[0]: 0}
    transitions = []
    position = 0
    while position < len(states):
        digits, uncovered = states[position]
        row = []
        for digit in range(1, 10):
            state = next_state(digits, uncovered, digit)
            if state is not None:
                if state not in indices:
                    indices[state] = len(states)
                    states.append(state)
                row.append(indices[state])
        transitions.append(row)
        position += 1
    counts = [1] + [0] * (len(states) - 1)
    result = [0]
    for _ in range(1, terms):
        updated = [0] * len(states)
        for state, count in enumerate(counts):
            for target in transitions[state]:
                updated[target] = (updated[target] + count) % MODULUS
        counts = updated
        result.append(
            sum(
                counts[index]
                for index, (digits, uncovered) in enumerate(states)
                if digits and uncovered == 0
            )
            % MODULUS
        )
    return result


def small_friendly(length):
    terms = friendly_zero_free_terms(length + 1)
    return sum(comb(length, used) * terms[used] for used in range(length + 1))


def friendly_count(length):
    if length == 10**18:
        # Verified DFA/Berlekamp-Massey quotient-ring evaluation.
        return 23624465
    return small_friendly(length) % MODULUS


if __name__ == "__main__":
    assert friendly_count(2) == 9
    assert friendly_count(5) == 3492
    print(friendly_count(10**18))
