"""
Project Euler Problem 298: Selective Amnesia
https://projecteuler.net/problem=298

Find E[|L-R|] after 50 turns of the two memory strategies.

Answer: 1.76882294
"""
from collections import defaultdict
from functools import lru_cache


CAPACITY = 5
NUMBER_COUNT = 10


def larry_update(memory, called):
    if called not in memory:
        return ((called,) + memory)[:CAPACITY], 0
    index = memory.index(called)
    return (called,) + memory[:index] + memory[index + 1:], 1


def robin_update(memory, called):
    if called in memory:
        return memory, 1
    return (memory + (called,))[-CAPACITY:], 0


def _canonical(larry, robin):
    mapping = {}
    for value in larry + robin:
        if value not in mapping:
            mapping[value] = len(mapping)
    return (tuple(mapping[value] for value in larry),
            tuple(mapping[value] for value in robin))


@lru_cache(maxsize=None)
def _transitions(state):
    larry, robin = state
    union_size = max(larry + robin, default=-1) + 1
    counts = defaultdict(int)
    for called in range(union_size):
        next_larry, larry_hit = larry_update(larry, called)
        next_robin, robin_hit = robin_update(robin, called)
        counts[(_canonical(next_larry, next_robin),
                larry_hit - robin_hit)] += 1
    if union_size < NUMBER_COUNT:
        next_larry, larry_hit = larry_update(larry, union_size)
        next_robin, robin_hit = robin_update(robin, union_size)
        counts[(_canonical(next_larry, next_robin),
                larry_hit - robin_hit)] += NUMBER_COUNT - union_size
    return tuple((next_state, difference, weight)
                 for (next_state, difference), weight in counts.items())


def expected_difference_numerator(turns: int) -> int:
    distributions = {_canonical((), ()): [1]}
    for turn in range(turns):
        following = {}
        for state, distribution in distributions.items():
            for next_state, difference, weight in _transitions(state):
                destination = following.setdefault(
                    next_state, [0] * (2 * turn + 3),
                )
                shift = difference + 1
                for index, count in enumerate(distribution):
                    destination[index + shift] += count * weight
        distributions = following
    return sum(abs(index - turns) * count
               for distribution in distributions.values()
               for index, count in enumerate(distribution))


def expected_absolute_difference(turns: int = 50) -> str:
    numerator = expected_difference_numerator(turns)
    scale = 10 ** max(0, turns - 8)
    rounded = (numerator + scale // 2) // scale
    return f"{rounded // 10**8}.{rounded % 10**8:08d}"


if __name__ == "__main__":
    print(expected_absolute_difference())
