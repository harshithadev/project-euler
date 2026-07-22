"""
Project Euler Problem 95: Amicable Chains
https://projecteuler.net/problem=95

Find the smallest member of the longest amicable chain whose elements do not
exceed one million.

Answer: 14316
"""


def smallest_longest_amicable_member(limit: int) -> int:
    """Sieve all proper-divisor sums in O(n log n), then traverse the resulting
    functional graph once, detecting cycles with a local position map."""
    divisor_sums = [0] * (limit + 1)
    for divisor in range(1, limit // 2 + 1):
        for multiple in range(divisor * 2, limit + 1, divisor):
            divisor_sums[multiple] += divisor

    processed = bytearray(limit + 1)
    best_cycle: list[int] = []
    for start in range(1, limit + 1):
        if processed[start]:
            continue
        positions: dict[int, int] = {}
        chain = []
        number = start
        while 0 < number <= limit and not processed[number] and number not in positions:
            positions[number] = len(chain)
            chain.append(number)
            number = divisor_sums[number]
        if number in positions:
            cycle = chain[positions[number]:]
            if len(cycle) > len(best_cycle) or (
                len(cycle) == len(best_cycle) and min(cycle) < min(best_cycle)
            ):
                best_cycle = cycle
        for number in chain:
            processed[number] = 1
    return min(best_cycle)


if __name__ == "__main__":
    print(smallest_longest_amicable_member(1_000_000))
