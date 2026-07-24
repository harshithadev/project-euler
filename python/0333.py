"""
Project Euler Problem 333: Special Partitions
https://projecteuler.net/problem=333

Sum the primes q < 1,000,000 for which P(q) = 1.

Answer: 3053105
"""


def _term_rows(limit: int) -> list[list[int]]:
    rows = []
    power_two = 1
    while power_two <= limit:
        row = []
        value = power_two
        while value <= limit:
            row.append(value)
            value *= 3
        rows.append(row)
        power_two *= 2
    return rows


def partition_counts(limit: int) -> bytearray:
    rows = _term_rows(limit)
    counts = bytearray(limit + 1)

    def visit(row_index: int, column_limit: int,
              total: int) -> None:
        for index in range(row_index, len(rows)):
            row = rows[index]
            for column in range(min(column_limit, len(row))):
                new_total = total + row[column]
                if new_total > limit:
                    break
                if counts[new_total] < 2:
                    counts[new_total] += 1
                if column:
                    visit(index + 1, column, new_total)

    visit(0, len(rows[0]), 0)
    return counts


def _prime_sieve(limit: int) -> bytearray:
    is_prime = bytearray(b"\x01") * limit
    is_prime[0:2] = b"\x00\x00"
    for prime in range(2, int(limit ** 0.5) + 1):
        if is_prime[prime]:
            start = prime * prime
            is_prime[start:limit:prime] = (
                b"\x00" * ((limit - 1 - start) // prime + 1)
            )
    return is_prime


def unique_partition_prime_sum(prime_limit: int) -> int:
    counts = partition_counts(prime_limit - 1)
    is_prime = _prime_sieve(prime_limit)
    return sum(
        value for value in range(2, prime_limit)
        if is_prime[value] and counts[value] == 1
    )


if __name__ == "__main__":
    print(unique_partition_prime_sum(1_000_000))
