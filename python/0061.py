"""
Project Euler Problem 61: Cyclical Figurate Numbers
https://projecteuler.net/problem=61

Find the sum of the unique ordered set of six 4-digit numbers — one each of
triangle, square, pentagonal, hexagonal, heptagonal, octagonal — where each
number's last two digits are the next number's first two digits, cyclically.

Answer: 28684
"""


def figurate_cycle_sum() -> int:
    def polygonal(sides: int) -> list[int]:
        out, n = [], 1
        while True:
            value = n * ((sides - 2) * n - (sides - 4)) // 2
            if value >= 10_000:
                return [v for v in out if v >= 1000]
            out.append(value)
            n += 1

    sets = {s: set(polygonal(s)) for s in range(3, 9)}

    def search(chain: list[int], used_types: set[int]) -> int | None:
        if len(chain) == 6:
            if chain[-1] % 100 == chain[0] // 100:
                return sum(chain)
            return None
        prefix = chain[-1] % 100
        if prefix < 10:
            return None
        for sides, values in sets.items():
            if sides in used_types:
                continue
            for v in values:
                if v // 100 == prefix:
                    result = search(chain + [v], used_types | {sides})
                    if result is not None:
                        return result
        return None

    # fix octagonal as the start to kill cyclic symmetry
    for start in sets[8]:
        result = search([start], {8})
        if result is not None:
            return result
    raise RuntimeError("not found")


if __name__ == "__main__":
    print(figurate_cycle_sum())
