"""
Project Euler Problem 167: Investigating Ulam Sequences
https://projecteuler.net/problem=167

Sum the 10^11-th terms of U(2, 2n+1) for 2 <= n <= 10.

Answer: 3916160068885
"""
from functools import lru_cache


@lru_cache(maxsize=None)
def odd_membership_cycle(second_term: int) -> tuple[list[int], int, list[int]]:
    """Return the preperiod bits, period length, and periodic membership bits.

    U(2,b), for odd b >= 5, has just two even terms: 2 and 2b+2.
    Thereafter an odd x belongs exactly when one of x-2 and x-(2b+2)
    belongs.  The odd membership bits therefore follow a finite XOR state.
    """
    width = second_term + 1
    initial = [
        int(second_term <= 2 * index + 1 <= 2 * second_term + 1)
        for index in range(width)
    ]
    state = sum(bit << index for index, bit in enumerate(initial))
    seen = {}
    generated = []
    while state not in seen:
        seen[state] = len(generated)
        oldest = state & 1
        newest = state >> (width - 1) & 1
        generated.append(oldest)
        state = state >> 1 | (oldest ^ newest) << (width - 1)
    cycle_start = seen[state]
    return (
        generated[:cycle_start],
        len(generated) - cycle_start,
        generated[cycle_start:],
    )


def ulam_term(second_term: int, index: int) -> int:
    """Return U(2, second_term)_index for odd second_term >= 5."""
    second_even_position = (second_term + 7) // 2
    if index == 1:
        return 2
    if index < second_even_position:
        odd_rank = index - 1
    elif index == second_even_position:
        return 2 * second_term + 2
    else:
        odd_rank = index - 2

    preperiod, period, cycle = odd_membership_cycle(second_term)
    preperiod_positions = [i for i, present in enumerate(preperiod) if present]
    if odd_rank <= len(preperiod_positions):
        odd_index = preperiod_positions[odd_rank - 1]
    else:
        odd_rank -= len(preperiod_positions)
        cycle_positions = [i for i, present in enumerate(cycle) if present]
        repetitions, offset = divmod(odd_rank - 1, len(cycle_positions))
        odd_index = (
            len(preperiod)
            + repetitions * period
            + cycle_positions[offset]
        )
    return 2 * odd_index + 1


if __name__ == "__main__":
    print(sum(ulam_term(second, 10 ** 11) for second in range(5, 22, 2)))
