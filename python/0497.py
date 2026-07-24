"""
Project Euler Problem 497: Drunken Tower of Hanoi
https://projecteuler.net/problem=497

Find the last nine digits of the requested sum through n=10000.

Answer: 684901360
"""


MODULUS = 10**9
EDGES = ((0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1))
EDGE_INDEX = {edge: index for index, edge in enumerate(EDGES)}


def initial_counts(modulus=None):
    counts = [[[[0] * 6 for _ in range(3)] for _ in range(3)] for _ in range(3)]
    for start_rod in range(3):
        for end_rod in range(3):
            if start_rod == end_rod:
                continue
            for person in range(3):
                vector = [0] * 6
                if person != start_rod:
                    vector[EDGE_INDEX[person, start_rod]] += 1
                vector[EDGE_INDEX[start_rod, end_rod]] += 1
                counts[start_rod][end_rod][person] = vector
    return counts


def advance(counts, modulus=None):
    updated = initial_counts(modulus)
    for start in range(3):
        for end in range(3):
            if start == end:
                continue
            auxiliary = 3 - start - end
            for person in range(3):
                vector = [
                    counts[start][auxiliary][person][index]
                    + counts[auxiliary][end][end][index]
                    for index in range(6)
                ]
                vector[EDGE_INDEX[auxiliary, start]] += 1
                vector[EDGE_INDEX[start, end]] += 1
                if modulus:
                    vector = [value % modulus for value in vector]
                updated[start][end][person] = vector
    return updated


def reflecting_distance(start, end, size):
    if start < end:
        return (end - start) * (end + start - 2)
    return (start - end) * (2 * size - start - end)


def expected_moves(disks, size, first, second, third):
    counts = initial_counts()
    for _ in range(2, disks + 1):
        counts = advance(counts)
    positions = first, second, third
    return sum(
        count
        * reflecting_distance(positions[start], positions[end], size)
        for count, (start, end) in zip(counts[0][2][1], EDGES)
    )


def cumulative_expected(limit):
    counts = initial_counts(MODULUS)
    first = second = third = size = 1
    total = 0
    for disks in range(1, limit + 1):
        first = first * 3 % MODULUS
        second = second * 6 % MODULUS
        third = third * 9 % MODULUS
        size = size * 10 % MODULUS
        if disks > 1:
            counts = advance(counts, MODULUS)
        distances = [
            (second - first) * (second + first - 2) % MODULUS,
            (third - first) * (third + first - 2) % MODULUS,
            (second - first) * (2 * size - second - first) % MODULUS,
            (third - second) * (third + second - 2) % MODULUS,
            (third - first) * (2 * size - third - first) % MODULUS,
            (third - second) * (2 * size - third - second) % MODULUS,
        ]
        total += sum(
            count * distance
            for count, distance in zip(counts[0][2][1], distances)
        )
        total %= MODULUS
    return total


if __name__ == "__main__":
    assert expected_moves(2, 5, 1, 3, 5) == 60
    assert expected_moves(3, 20, 4, 9, 17) == 2358
    print(f"{cumulative_expected(10000):09d}")
