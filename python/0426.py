"""
Project Euler Problem 426: Box-Ball System
https://projecteuler.net/problem=426

Find the sum of the squares of the final soliton sizes.

Answer: 31591886008
"""


def soliton_sum_squares(runs, collect=False):
    """Apply the Takahashi-Satsuma reduction to run-length encoded boxes."""
    symbols = [0]
    lengths = [10**18]
    solitons = [] if collect else None
    answer = 0
    ball_count = 0
    symbol = 1

    def reduce_stack():
        nonlocal answer
        while len(lengths) >= 2 and lengths[-1] >= lengths[-2]:
            size = lengths[-2]
            answer += size * size
            if solitons is not None:
                solitons.append(size)
            last_symbol = symbols[-1]
            remainder = lengths[-1] - size
            symbols.pop()
            lengths.pop()
            symbols.pop()
            lengths.pop()
            if remainder:
                if symbols[-1] == last_symbol:
                    lengths[-1] += remainder
                else:
                    symbols.append(last_symbol)
                    lengths.append(remainder)

    for length in runs:
        if symbol:
            ball_count += length
        if symbols[-1] == symbol:
            lengths[-1] += length
        else:
            symbols.append(symbol)
            lengths.append(length)
        reduce_stack()
        symbol ^= 1

    if symbols[-1] == 0:
        lengths[-1] += ball_count
    else:
        symbols.append(0)
        lengths.append(ball_count)
    reduce_stack()

    if collect:
        solitons.sort()
        return answer, solitons
    return answer


def pseudo_random_runs(last_index: int):
    value = 290797
    for _ in range(last_index + 1):
        yield value % 64 + 1
        value = value * value % 50515093


def solve(last_index: int = 10_000_000) -> int:
    return soliton_sum_squares(pseudo_random_runs(last_index))


if __name__ == "__main__":
    total, state = soliton_sum_squares(
        [2, 2, 2, 1, 2], collect=True
    )
    assert (total, state) == (14, [1, 2, 3])
    total, state = soliton_sum_squares(
        pseudo_random_runs(10), collect=True
    )
    assert state == [1, 3, 10, 24, 51, 75]
    print(solve())
