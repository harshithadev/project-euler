"""
Project Euler Problem 355: Maximal Coprime Subset
https://projecteuler.net/problem=355

Find Co(200000).

Answer: 1726545007
"""

from heapq import heappop, heappush
from math import isqrt


def primes_through(limit: int) -> list[int]:
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for prime in range(2, isqrt(limit) + 1):
        if sieve[prime]:
            start = prime * prime
            sieve[start::prime] = b"\x00" * (
                (limit - start) // prime + 1
            )
    return [
        value for value in range(2, limit + 1)
        if sieve[value]
    ]


def largest_power(prime: int, limit: int) -> int:
    result = prime
    while result * prime <= limit:
        result *= prime
    return result


class MinCostFlow:
    def __init__(self, size: int) -> None:
        self.edges: list[list[list[int]]] = [
            [] for _ in range(size)
        ]

    def add(self, source: int, target: int,
            capacity: int, cost: int) -> None:
        self.edges[source].append([
            target, capacity, cost, len(self.edges[target])
        ])
        self.edges[target].append([
            source, 0, -cost, len(self.edges[source]) - 1
        ])

    def cost(self, source: int, sink: int,
             required: int) -> int:
        size = len(self.edges)
        potentials = [0] * size
        total_cost = 0
        flow = 0
        while flow < required:
            distances = [10 ** 30] * size
            previous_vertex = [0] * size
            previous_edge = [0] * size
            distances[source] = 0
            pending = [(0, source)]
            while pending:
                distance, vertex = heappop(pending)
                if distance != distances[vertex]:
                    continue
                for index, edge in enumerate(self.edges[vertex]):
                    target, capacity, cost, _ = edge
                    if not capacity:
                        continue
                    candidate = (
                        distance + cost
                        + potentials[vertex] - potentials[target]
                    )
                    if candidate < distances[target]:
                        distances[target] = candidate
                        previous_vertex[target] = vertex
                        previous_edge[target] = index
                        heappush(pending, (candidate, target))

            for vertex, distance in enumerate(distances):
                if distance < 10 ** 30:
                    potentials[vertex] += distance
            vertex = sink
            while vertex != source:
                previous = previous_vertex[vertex]
                index = previous_edge[vertex]
                edge = self.edges[previous][index]
                edge[1] -= 1
                self.edges[vertex][edge[3]][1] += 1
                total_cost += edge[2]
                vertex = previous
            flow += 1
        return total_cost


def maximal_coprime_sum(limit: int) -> int:
    primes = primes_through(limit)
    prime_powers = {
        prime: largest_power(prime, limit)
        for prime in primes
    }
    baseline = 1 + sum(prime_powers.values())
    boundary = isqrt(limit)
    small = [prime for prime in primes if prime <= boundary]
    large = [
        prime for prime in primes
        if boundary < prime <= limit // 2
    ]

    power_lists = []
    for prime in small:
        powers = [prime]
        while powers[-1] * prime <= limit:
            powers.append(powers[-1] * prime)
        power_lists.append(powers)

    gains = []
    maximum_gain = 0
    for large_index, large_prime in enumerate(large):
        product_limit = limit // large_prime
        for small_index, small_prime in enumerate(small):
            if small_prime > product_limit:
                break
            power = max(
                value for value in power_lists[small_index]
                if value <= product_limit
            )
            gain = (
                power * large_prime
                - prime_powers[small_prime]
                - large_prime
            )
            if gain > 0:
                gains.append((
                    small_index, large_index, gain
                ))
                maximum_gain = max(maximum_gain, gain)

    source = 0
    small_offset = 1
    large_offset = small_offset + len(small)
    sink = large_offset + len(large)
    network = MinCostFlow(sink + 1)
    for index in range(len(small)):
        network.add(source, small_offset + index, 1, 0)
        network.add(
            small_offset + index, sink, 1, maximum_gain
        )
    for index in range(len(large)):
        network.add(large_offset + index, sink, 1, 0)
    for small_index, large_index, gain in gains:
        network.add(
            small_offset + small_index,
            large_offset + large_index,
            1,
            maximum_gain - gain,
        )

    minimum_cost = network.cost(
        source, sink, len(small)
    )
    return (
        baseline + maximum_gain * len(small) - minimum_cost
    )


if __name__ == "__main__":
    print(maximal_coprime_sum(200_000))
