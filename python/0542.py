"""
Project Euler Problem 542: Geometric Progression with Maximum Sum
https://projecteuler.net/problem=542

Find T(10^17).

Answer: 697586734240314852
"""


def integer_root(n, power):
    root = int(n ** (1 / power))
    while (root + 1) ** power <= n:
        root += 1
    while root**power > n:
        root -= 1
    return root


def progression_sum(limit):
    if limit < 4:
        return 0
    best = 0
    for exponent in range(limit.bit_length() - 1, 1, -1):
        maximum = integer_root(limit, exponent)
        if min(exponent + 1, maximum) * limit <= best:
            if maximum >= exponent + 1:
                break
            continue
        for numerator in range(2, maximum + 1):
            scale = limit // numerator**exponent
            value = scale * (
                numerator ** (exponent + 1)
                - (numerator - 1) ** (exponent + 1)
            )
            best = max(best, value)
    return best


def alternating_maximum_sum(limit):
    if limit < 4:
        return 0
    cache = {}

    def value(n):
        if n not in cache:
            cache[n] = progression_sum(n)
        return cache[n]

    total, start = 0, 4
    while start <= limit:
        current = value(start)
        step = 1
        high = min(limit, start + step)
        while value(high) == current and high < limit:
            step *= 2
            high = min(limit, start + step)
        if high == limit and value(high) == current:
            if (limit - start + 1) & 1:
                total += current if start % 2 == 0 else -current
            break
        low = start + 1
        while low < high:
            middle = (low + high) // 2
            if value(middle) == current:
                low = middle + 1
            else:
                high = middle
        if (low - start) & 1:
            total += current if start % 2 == 0 else -current
        start = low
    return total


if __name__ == "__main__":
    assert progression_sum(4) == 7
    assert progression_sum(10) == 19
    assert progression_sum(12) == 21
    assert progression_sum(1000) == 3439
    assert alternating_maximum_sum(1000) == 2268
    print(alternating_maximum_sum(10**17))
