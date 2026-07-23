"""
Project Euler Problem 280: Ant and Seeds
https://projecteuler.net/problem=280

Find the expected time for an ant to move five seeds across a 5 by 5 grid.

Answer: 430.088247
"""
from collections import deque

import numpy as np
from numba import njit


GRID_SIZE = 5
ALL_SEEDS = (1 << GRID_SIZE) - 1


def _next_states(state):
    x, y, carrying, top, bottom = state
    destinations = []
    adjacent = []
    if x:
        adjacent.append((x - 1, y))
    if x + 1 < GRID_SIZE:
        adjacent.append((x + 1, y))
    if y:
        adjacent.append((x, y - 1))
    if y + 1 < GRID_SIZE:
        adjacent.append((x, y + 1))

    for next_x, next_y in adjacent:
        next_carrying, next_top, next_bottom = carrying, top, bottom
        if next_y == 0 and next_carrying and not next_top & (1 << next_x):
            next_carrying = False
            next_top |= 1 << next_x
        elif (next_y == GRID_SIZE - 1 and not next_carrying
              and next_bottom & (1 << next_x)):
            next_carrying = True
            next_bottom &= ~(1 << next_x)
        if next_top == ALL_SEEDS and not next_carrying:
            destinations.append(None)
        else:
            destinations.append(
                (next_x, next_y, next_carrying, next_top, next_bottom)
            )
    return destinations


def _transition_table():
    initial = (2, 2, False, 0, ALL_SEEDS)
    states = [initial]
    indices = {initial: 0}
    pending = deque([initial])
    rows = []
    while pending:
        state = pending.popleft()
        row = []
        for destination in _next_states(state):
            if destination is None:
                row.append(-1)
                continue
            if destination not in indices:
                indices[destination] = len(states)
                states.append(destination)
                pending.append(destination)
            row.append(indices[destination])
        rows.append(row)

    transitions = np.full((len(states), 4), -1, dtype=np.int64)
    degrees = np.empty(len(states), dtype=np.int64)
    for index, row in enumerate(rows):
        degrees[index] = len(row)
        transitions[index, :len(row)] = row
    return transitions, degrees


@njit
def _absorption_expectation(transitions, degrees, tolerance):
    probability = np.zeros(len(degrees), dtype=np.float64)
    following = np.zeros(len(degrees), dtype=np.float64)
    probability[0] = 1.0
    expected = 0.0
    while True:
        surviving = probability.sum()
        expected += surviving
        if surviving < tolerance:
            return expected
        following[:] = 0.0
        for state in range(len(degrees)):
            share = probability[state] / degrees[state]
            for move in range(degrees[state]):
                destination = transitions[state, move]
                if destination >= 0:
                    following[destination] += share
        probability, following = following, probability


def expected_steps() -> float:
    transitions, degrees = _transition_table()
    return _absorption_expectation(transitions, degrees, 1e-14)


if __name__ == "__main__":
    print(f"{expected_steps():.6f}")
