"""
Project Euler Problem 173: Hollow Square Laminae I
https://projecteuler.net/problem=173

Count square laminae constructible with at most one million tiles.

Answer: 1572729
"""


def lamina_type_counts(tile_limit: int) -> bytearray:
    """Count outer/inner square pairs for every tile total."""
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


def lamina_count(tile_limit: int) -> int:
    return sum(lamina_type_counts(tile_limit))


if __name__ == "__main__":
    print(lamina_count(1_000_000))
