"""
Project Euler Problem 122: Efficient Exponentiation
https://projecteuler.net/problem=122

Sum the minimum multiplication counts needed to form n^k for k from 1
through 200.

Answer: 1582
"""


def minimum_addition_chain_length(target: int) -> int:
    """Iterative deepening explores strictly increasing addition chains.
    Doubling bounds prune branches that cannot reach the target in time."""
    if target == 1:
        return 0

    def search(chain: list[int], remaining: int) -> bool:
        largest = chain[-1]
        if remaining == 0:
            return largest == target
        if largest << remaining < target:
            return False

        candidates = set()
        for i in range(len(chain) - 1, -1, -1):
            for j in range(i, -1, -1):
                value = chain[i] + chain[j]
                if largest < value <= target:
                    candidates.add(value)
        for value in sorted(candidates, reverse=True):
            chain.append(value)
            if search(chain, remaining - 1):
                return True
            chain.pop()
        return False

    depth = (target - 1).bit_length()
    while not search([1], depth):
        depth += 1
    return depth


def addition_chain_length_sum(limit: int) -> int:
    return sum(minimum_addition_chain_length(target) for target in range(1, limit + 1))


if __name__ == "__main__":
    print(addition_chain_length_sum(200))
