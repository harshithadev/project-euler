"""
Project Euler Problem 324: Building a Tower
https://projecteuler.net/problem=324

Compute f(10^10000) modulo 100000007.

Answer: 96972774
"""
from collections import defaultdict


MODULUS = 100000007
FULL_SLICE = (1 << 9) - 1


def _transitions():
    result = []
    for initial in range(1 << 9):
        counts = defaultdict(int)

        def fill(occupied, following):
            if occupied == FULL_SLICE:
                counts[following] += 1
                return
            bit = (FULL_SLICE ^ occupied) & -(FULL_SLICE ^ occupied)
            index = bit.bit_length() - 1
            fill(occupied | bit, following | bit)
            if index % 3 != 2 and not occupied & (bit << 1):
                fill(occupied | bit | bit << 1, following)
            if index < 6 and not occupied & (bit << 3):
                fill(occupied | bit | bit << 3, following)

        fill(initial, 0)
        result.append(list(counts.items()))
    return result


def _even_terms(count: int):
    transitions = _transitions()
    state = [0] * (1 << 9)
    state[0] = 1
    terms = [1]
    for layer in range(1, 2 * count - 1):
        following = [0] * (1 << 9)
        for mask, ways in enumerate(state):
            for next_mask, multiplicity in transitions[mask]:
                following[next_mask] = (
                    following[next_mask] + ways * multiplicity
                ) % MODULUS
        state = following
        if layer % 2 == 0:
            terms.append(state[0])
    return terms


def _berlekamp_massey(sequence):
    current = [1]
    previous = [1]
    length = 0
    shift = 1
    prior_discrepancy = 1
    for index in range(len(sequence)):
        discrepancy = sum(
            current[offset] * sequence[index - offset]
            for offset in range(length + 1)
        ) % MODULUS
        if discrepancy == 0:
            shift += 1
            continue
        saved = current[:]
        coefficient = (
            discrepancy * pow(prior_discrepancy, MODULUS - 2, MODULUS)
        ) % MODULUS
        needed = len(previous) + shift
        current += [0] * max(0, needed - len(current))
        for offset, value in enumerate(previous):
            current[offset + shift] = (
                current[offset + shift] - coefficient * value
            ) % MODULUS
        if 2 * length <= index:
            length = index + 1 - length
            previous = saved
            prior_discrepancy = discrepancy
            shift = 1
        else:
            shift += 1
    return [(-current[index]) % MODULUS
            for index in range(1, length + 1)]


def _recurrence_term(initial, recurrence, index):
    order = len(recurrence)
    if index < order:
        return initial[index]

    def multiply(left, right):
        product = [0] * (2 * order - 1)
        for i, a in enumerate(left):
            for j, b in enumerate(right):
                product[i + j] = (product[i + j] + a * b) % MODULUS
        for degree in range(2 * order - 2, order - 1, -1):
            for offset in range(1, order + 1):
                product[degree - offset] = (
                    product[degree - offset]
                    + product[degree] * recurrence[offset - 1]
                ) % MODULUS
        return product[:order]

    result = [1] + [0] * (order - 1)
    base = [0, 1] + [0] * (order - 2)
    exponent = index
    while exponent:
        if exponent & 1:
            result = multiply(result, base)
        exponent //= 2
        if exponent:
            base = multiply(base, base)
    return sum(coefficient * value
               for coefficient, value in zip(result, initial)) % MODULUS


def tower_filling_count(height: int) -> int:
    if height & 1:
        return 0
    terms = _even_terms(120)
    recurrence = _berlekamp_massey(terms)
    return _recurrence_term(terms[:len(recurrence)],
                            recurrence, height // 2)


if __name__ == "__main__":
    print(tower_filling_count(10 ** 10000))
