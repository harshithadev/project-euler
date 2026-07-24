"""
Project Euler Problem 574: Verifying Primes
https://projecteuler.net/problem=574

Find S(3800).

Answer: 5780447552057000454
"""

from bisect import bisect_left
from math import isqrt, prod


def primes_through(limit):
    flags = bytearray(b"\1") * (limit + 1)
    flags[:2] = b"\0\0"
    for prime in range(2, isqrt(limit) + 1):
        if flags[prime]:
            flags[prime * prime : limit + 1 : prime] = b"\0" * (
                (limit - prime * prime) // prime + 1
            )
    return [n for n in range(2, limit + 1) if flags[n]]


def crt_data(primes):
    data = {}
    for index, q in enumerate(primes):
        smaller = primes[:index]
        modulus = prod(smaller)
        bases = [
            (modulus // prime)
            * pow(modulus // prime, -1, prime)
            % modulus
            for prime in smaller
        ] if smaller else []
        data[q] = smaller, modulus, bases
    return data


def subset_sums(terms, modulus):
    result = [0]
    for term in terms:
        result += [(value + term) % modulus for value in result]
    return result


def minimum_difference_b(prime, data):
    smaller, modulus, bases = data
    if not smaller:
        return 1
    terms = [
        (-prime % factor) * basis % modulus
        for factor, basis in zip(smaller, bases)
    ]
    middle = len(terms) // 2
    left = subset_sums(terms[:middle], modulus)
    right = sorted(subset_sums(terms[middle:], modulus))
    best = modulus
    for values in (left, right):
        for value in values:
            if value and value % prime:
                best = min(best, value)
    for value in left:
        position = bisect_left(right, modulus - value)
        while position < len(right):
            residue = value + right[position] - modulus
            if residue < 0 or residue >= best:
                break
            if residue and residue % prime:
                best = residue
                break
            position += 1
    return best


def maximum_sum_b(prime, data):
    smaller, modulus, bases = data
    limit = prime // 2
    if not smaller:
        return limit
    if modulus > (prime - limit) * limit:
        return None
    terms = [
        (prime % factor) * basis % modulus
        for factor, basis in zip(smaller, bases)
    ]
    best = 0
    for residue in subset_sums(terms, modulus):
        if residue == 0:
            candidate = limit // modulus * modulus
        elif residue <= limit:
            candidate = residue + (limit - residue) // modulus * modulus
        else:
            continue
        best = max(best, candidate)
    return best or None


def verification_sum(limit):
    primes = primes_through(limit + 100)
    targets = [prime for prime in primes if prime < limit]
    maximum_q = next(q for q in primes if q * q > targets[-1])
    q_primes = [prime for prime in primes if prime <= maximum_q]
    data = crt_data(q_primes)
    total = 0
    for prime in targets:
        q = next(q for q in q_primes if q * q > prime)
        q_data = data[q]
        difference_a = prime + minimum_difference_b(prime, q_data)
        sum_b = maximum_sum_b(prime, q_data)
        total += min(difference_a, prime - sum_b) if sum_b else difference_a
    return total


if __name__ == "__main__":
    assert verification_sum(10) == 10
    assert verification_sum(200) == 7177
    print(verification_sum(3800))
