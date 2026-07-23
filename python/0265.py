"""
Project Euler Problem 265: Binary Circles
https://projecteuler.net/problem=265

Sum the canonical numeric representations of binary de Bruijn circles of
order 5.

Answer: 209110240768
"""


def binary_circle_sum(order: int) -> int:
    window_mask = (1 << order) - 1
    complete_history = (1 << (1 << order)) - 1

    def search(history: int, sequence: int) -> int:
        if history == complete_history:
            # The final order-1 bits merely close the cycle.
            return sequence >> (order - 1)
        shifted = (sequence << 1) & window_mask
        total = 0
        for bit in (0, 1):
            window = shifted | bit
            if not history & (1 << window):
                total += search(
                    history | (1 << window), (sequence << 1) | bit
                )
        return total

    # Fix the all-zero window first to remove rotational duplicates.
    return search(1, 0)


if __name__ == "__main__":
    print(binary_circle_sum(5))
