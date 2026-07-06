"""
Project Euler Problem 60: Prime Pair Sets
https://projecteuler.net/problem=60

Find the lowest sum of a set of five primes where any two concatenate
(in either order) to another prime.

Answer: 26033
"""
from functools import lru_cache

from sympy import isprime, primerange


@lru_cache(maxsize=None)
def pair_ok(a: int, b: int) -> bool:
    return isprime(int(f"{a}{b}")) and isprime(int(f"{b}{a}"))


def lowest_five_set_sum(limit: int = 10_000) -> int:
    """Greedy clique search over the pair-compatibility graph. Primes are
    grouped by residue mod 3 (mixing residues 1 and 2 always yields a
    concatenation divisible by 3), which shrinks the graph dramatically."""
    primes = [p for p in primerange(3, limit) if p != 5]  # 2 and 5 can't pair
    best = None

    def extend(clique: list[int], candidates: list[int], total: int) -> None:
        nonlocal best
        if best is not None and total >= best:
            return
        if len(clique) == 5:
            best = total
            return
        for i, p in enumerate(candidates):
            if best is not None and total + p * (5 - len(clique)) >= best:
                break  # candidates ascend; nothing further can improve
            if all(pair_ok(q, p) for q in clique):
                extend(clique + [p], candidates[i + 1:], total + p)

    for residue_group in (
        [p for p in primes if p % 3 == 1] + [3],
        [p for p in primes if p % 3 == 2] + [3],
    ):
        group = sorted(residue_group)
        extend([], group, 0)
    return best


if __name__ == "__main__":
    print(lowest_five_set_sum())
