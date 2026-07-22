"""
Project Euler Problem 174: Hollow Square Laminae II
https://projecteuler.net/problem=174

Count tile totals up to one million that form between 1 and 10 laminae.

Answer: 209566
"""
def lamina_type_counts(tile_limit: int) -> bytearray:
    counts = bytearray(tile_limit + 1)
    outer = 3
    while 4 * (outer - 1) <= tile_limit:
        inner = outer - 2
        while inner > 0:
            tiles = outer * outer - inner * inner
            if tiles > tile_limit:
                break
            counts[tiles] += 1
            inner -= 2
        outer += 1
    return counts


def tile_type_count(tile_limit: int, maximum_type: int) -> int:
    counts = lamina_type_counts(tile_limit)
    return sum(1 for count in counts if 1 <= count <= maximum_type)


if __name__ == "__main__":
    print(tile_type_count(1_000_000, 10))
