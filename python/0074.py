"""
Project Euler Problem 74: Digit Factorial Chains
https://projecteuler.net/problem=74

How many digit-factorial chains starting below one million contain exactly
sixty non-repeating terms?

Answer: 402
"""
from math import factorial

FACTS = [factorial(d) for d in range(10)]


def digit_factorial(n: int) -> int:
    s = 0
    while n:
        s += FACTS[n % 10]
        n //= 10
    return s or FACTS[0]


def sixty_term_chains(limit: int) -> int:
    """Memoize chain lengths: once a chain reaches a known value, its length
    is steps + cached; loops are handled by the known loop entry values."""
    lengths: dict[int, int] = {}
    count = 0
    for start in range(1, limit):
        chain = []
        n = start
        seen = set()
        while n not in lengths and n not in seen:
            seen.add(n)
            chain.append(n)
            n = digit_factorial(n)
        base = lengths.get(n, 0)  # 0 if we hit our own chain (a fresh loop)
        if n in seen:
            # walk found a new cycle: everything from cycle start has length = cycle size
            idx = chain.index(n)
            cycle = chain[idx:]
            for c in cycle:
                lengths[c] = len(cycle)
            for i, c in enumerate(chain[:idx]):
                lengths[c] = idx - i + len(cycle)
        else:
            for i, c in enumerate(reversed(chain)):
                lengths[c] = base + i + 1
        if lengths[start] == 60:
            count += 1
    return count


if __name__ == "__main__":
    print(sixty_term_chains(1_000_000))
