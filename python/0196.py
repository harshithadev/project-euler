"""
Project Euler Problem 196: Prime Triplets
https://projecteuler.net/problem=196

Find S(5,678,027) + S(7,208,785).

Answer: 322303240771079935
"""
from math import isqrt


def primes_up_to(limit: int) -> list[int]:
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for prime in range(2, isqrt(limit) + 1):
        if sieve[prime]:
            start = prime * prime
            sieve[start::prime] = b"\x00" * ((limit - start) // prime + 1)
    return [number for number, flag in enumerate(sieve) if flag]


def row_start(row: int) -> int:
    return row * (row - 1) // 2 + 1


def prime_triplet_sum(row: int, base_primes: list[int] | None = None) -> int:
    """Return S(row), using a segmented sieve for the five relevant rows."""
    first_row = max(1, row - 2)
    last_row = row + 2
    low = row_start(first_row)
    high = last_row * (last_row + 1) // 2

    if base_primes is None:
        base_primes = primes_up_to(isqrt(high))

    segment = bytearray(b"\x01") * (high - low + 1)
    if low == 1:
        segment[0] = 0
    for prime in base_primes:
        start = max(prime * prime, ((low + prime - 1) // prime) * prime)
        if start > high:
            break
        segment[start - low::prime] = b"\x00" * ((high - start) // prime + 1)

    def is_prime_at(candidate_row: int, column: int) -> bool:
        if candidate_row < first_row or candidate_row > last_row:
            return False
        if column < 0 or column >= candidate_row:
            return False
        value = row_start(candidate_row) + column
        return bool(segment[value - low])

    def prime_neighbours(candidate_row: int, column: int, stop: int = 8) -> int:
        count = 0
        for row_delta in (-1, 0, 1):
            for column_delta in (-1, 0, 1):
                if row_delta == 0 and column_delta == 0:
                    continue
                if is_prime_at(candidate_row + row_delta, column + column_delta):
                    count += 1
                    if count >= stop:
                        return count
        return count

    total = 0
    start = row_start(row)
    for column in range(row):
        if not segment[start + column - low]:
            continue

        neighbours = []
        for row_delta in (-1, 0, 1):
            for column_delta in (-1, 0, 1):
                if row_delta == 0 and column_delta == 0:
                    continue
                neighbour_row = row + row_delta
                neighbour_column = column + column_delta
                if is_prime_at(neighbour_row, neighbour_column):
                    neighbours.append((neighbour_row, neighbour_column))

        belongs_to_triplet = len(neighbours) >= 2
        if len(neighbours) == 1:
            neighbour_row, neighbour_column = neighbours[0]
            belongs_to_triplet = prime_neighbours(
                neighbour_row, neighbour_column, stop=2
            ) >= 2

        if belongs_to_triplet:
            total += start + column

    return total


if __name__ == "__main__":
    rows = (5_678_027, 7_208_785)
    largest_value = (rows[-1] + 2) * (rows[-1] + 3) // 2
    primes = primes_up_to(isqrt(largest_value))
    print(sum(prime_triplet_sum(row, primes) for row in rows))
