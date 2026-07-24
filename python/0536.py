"""
Project Euler Problem 536: Modulo Power Identity
https://projecteuler.net/problem=536

Find S(10^12).

Answer: 3557005261906288
"""

from math import gcd, isqrt


def primes_through(limit):
    flags = bytearray(b"\1") * (limit + 1)
    flags[:2] = b"\0\0"
    flags[4::2] = b"\0" * (((limit - 4) // 2) + 1)
    for prime in range(3, isqrt(limit) + 1, 2):
        if flags[prime]:
            flags[prime * prime : limit + 1 : 2 * prime] = b"\0" * (
                (limit - prime * prime) // (2 * prime) + 1
            )
    return flags, [2] + [n for n in range(3, limit + 1, 2) if flags[n]]


def modulo_power_identity_sum(limit):
    prime_limit = isqrt(limit + 4) + 5
    is_prime, primes = primes_through(prime_limit)
    odd = primes[1:]
    after_three = [p for p in odd if p != 3]
    two_mod_three = [p for p in after_three if p % 3 == 2]
    total = 2 if limit >= 2 else 0

    def progression(product, period, minimum):
        divisor = gcd(product, period)
        if 3 % divisor:
            return None
        step = period // divisor
        residue = (
            0
            if step == 1
            else (-3 // divisor) * pow(product // divisor, -1, step) % step
        )
        first = residue
        if first < minimum:
            first += (minimum - first + step - 1) // step * step
        return step, residue, first

    def count_last(product, values, start, low, step, residue):
        nonlocal total
        if start >= len(values):
            return
        low = max(low, values[start])
        high = min(limit // product, prime_limit)
        if low > high:
            return
        if step <= 2:
            for prime in values[start:]:
                if prime > high:
                    break
                if prime >= low and (prime - residue) % step == 0:
                    if (product + 3) % (prime - 1) == 0:
                        total += product * prime
        else:
            candidate = residue
            if candidate < low:
                candidate += (low - candidate + step - 1) // step * step
            for prime in range(candidate, high + 1, step):
                if is_prime[prime] and (product + 3) % (prime - 1) == 0:
                    total += product * prime

    def search(product, period, values, start):
        nonlocal total
        if (product + 3) % period == 0:
            total += product
        if start >= len(values):
            return
        bound = isqrt(limit // product)
        possible = progression(product, period, values[start])
        if possible is None or product * possible[2] > limit:
            return
        step, residue, _ = possible
        count_last(product, values, start, bound + 1, step, residue)
        for index in range(start, len(values)):
            prime = values[index]
            if prime > bound:
                break
            new_product = product * prime
            new_period = period // gcd(period, prime - 1) * (prime - 1)
            if gcd(new_product, new_period) in (1, 3):
                search(new_product, new_period, values, index + 1)

    if limit >= 3:
        search(3, 2, after_three, 0)
    search(1, 1, two_mod_three, 0)
    return total


if __name__ == "__main__":
    assert modulo_power_identity_sum(100) == 32
    assert modulo_power_identity_sum(10**6) == 22868117
    print(modulo_power_identity_sum(10**12))
