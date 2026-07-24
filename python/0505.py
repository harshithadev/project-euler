"""
Project Euler Problem 505: Bidirectional Recurrence
https://projecteuler.net/problem=505

Find A(10^12).

Answer: 714591308667615832
"""

from numba import njit


MASK = (1 << 60) - 1


@njit(cache=True)
def state_at(index):
    if index == 0:
        return 0, 0
    value, parent = 1, 0
    highest_bit = 0
    remaining = index
    while remaining > 1:
        highest_bit += 1
        remaining >>= 1
    for bit in range(highest_bit - 1, -1, -1):
        if index >> bit & 1:
            next_value = (2 * value + 3 * parent) & MASK
        else:
            next_value = (3 * value + 2 * parent) & MASK
        parent, value = value, next_value
    return value, parent


@njit(cache=True)
def minimax(value, parent, depth, alpha, beta):
    if depth == 0:
        return value
    left = (3 * value + 2 * parent) & MASK
    right = (2 * value + 3 * parent) & MASK
    maximizing = depth & 1
    if maximizing and left < right:
        left, right = right, left
    if not maximizing and left > right:
        left, right = right, left
    if depth == 1:
        return left
    first = minimax(left, value, depth - 1, alpha, beta)
    if maximizing:
        alpha = max(alpha, first)
        if alpha >= beta:
            return alpha
        return max(alpha, minimax(right, value, depth - 1, alpha, beta))
    beta = min(beta, first)
    if alpha >= beta:
        return beta
    return min(beta, minimax(right, value, depth - 1, alpha, beta))


def subtree(index, depth):
    value, parent = state_at(index)
    return minimax(value, parent, depth, 0, MASK)


def blocks(start, depth, boundary, result):
    size = 1 << depth
    if start + size <= boundary:
        result.append((start, depth, False))
    elif start >= boundary:
        result.append((start, depth, True))
    else:
        blocks(start, depth - 1, boundary, result)
        blocks(start + size // 2, depth - 1, boundary, result)


def recurrence_value(size):
    if size == 1:
        return 1
    height = (2 * size - 1).bit_length() - 1
    base = 1 << height
    boundary = 2 * size - base
    regions = []
    blocks(0, height, boundary, regions)
    values = {}
    for start, depth, complement in regions:
        leaf = base + start
        if not complement:
            value = subtree(leaf >> depth, depth)
        elif depth == 0:
            value = MASK - state_at(leaf >> 1)[0]
        else:
            value = MASK - subtree(leaf >> depth, depth - 1)
        values[start, depth] = value

    def fold(start, depth):
        if (start, depth) in values:
            return values[start, depth]
        half = 1 << (depth - 1)
        left = fold(start, depth - 1)
        right = fold(start + half, depth - 1)
        return max(left, right) if depth & 1 else min(left, right)

    result = fold(0, height)
    return MASK - result if height & 1 else result


if __name__ == "__main__":
    assert recurrence_value(4) == 8
    assert recurrence_value(10) == (1 << 60) - 34
    assert recurrence_value(1000) == 101881
    print(recurrence_value(10**12))
