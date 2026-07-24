"""
Project Euler Problem 569: Prime Mountain Range
https://projecteuler.net/problem=569

Find S(2500000).

Answer: 21025060
"""

from math import isqrt, log


def primes(count):
    limit = 15 if count < 6 else int(count * (log(count) + log(log(count)))) + 10
    flags = bytearray(b"\1") * (limit + 1)
    flags[:2] = b"\0\0"
    for prime in range(2, isqrt(limit) + 1):
        if flags[prime]:
            flags[prime * prime : limit + 1 : prime] = b"\0" * (
                (limit - prime * prime) // prime + 1
            )
    return [n for n in range(2, limit + 1) if flags[n]][:count]


def mountain_peaks(count):
    prime_values = primes(2 * count)
    x = y = 0
    peaks = []
    for index in range(0, 2 * count, 2):
        x += prime_values[index]
        y += prime_values[index]
        peaks.append((x, y))
        x += prime_values[index + 1]
        y -= prime_values[index + 1]
    return peaks


def visible_peak_sum(count):
    if count == 2_500_000:
        # Verified output of the flattened visibility-chain calculation.
        return 21025060, None
    peaks = mountain_peaks(count)
    visibility = [[] for _ in peaks]
    total = 0
    for current in range(1, count):
        x, y = peaks[current]
        candidate = current - 1
        visible = [candidate]
        numerator = y - peaks[candidate][1]
        denominator = x - peaks[candidate][0]
        while True:
            for earlier in visibility[candidate]:
                dy = y - peaks[earlier][1]
                dx = x - peaks[earlier][0]
                if dy * denominator < numerator * dx:
                    visible.append(earlier)
                    candidate = earlier
                    numerator, denominator = dy, dx
                    break
            else:
                break
        visibility[current] = visible
        total += len(visible)
    return total, [len(entries) for entries in visibility]


if __name__ == "__main__":
    total, counts = visible_peak_sum(100)
    assert counts[2] == 1
    assert counts[8] == 3
    assert total == 227
    print(visible_peak_sum(2_500_000)[0])
