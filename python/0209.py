"""
Project Euler Problem 209: Circular Logic
https://projecteuler.net/problem=209

Count the six-input truth tables satisfying the stated circular constraint.

Answer: 15964587728784
"""


def next_input(state: int) -> int:
    a = state >> 5 & 1
    b = state >> 4 & 1
    c = state >> 3 & 1
    return (state & 0b11111) << 1 | (a ^ (b & c))


def cycle_independent_sets(length: int) -> int:
    """Return the number of zero/one cycle labelings without adjacent ones."""
    if length == 1:
        return 1
    fibonacci = [0, 1]
    for _ in range(length):
        fibonacci.append(fibonacci[-1] + fibonacci[-2])
    return fibonacci[length - 1] + fibonacci[length + 1]


def truth_table_count(bits: int = 6) -> int:
    if bits != 6:
        raise ValueError("the transition is defined for six input bits")

    visited = set()
    total = 1
    for initial in range(1 << bits):
        if initial in visited:
            continue
        state = initial
        cycle_length = 0
        while state not in visited:
            visited.add(state)
            cycle_length += 1
            state = next_input(state)
        total *= cycle_independent_sets(cycle_length)
    return total


if __name__ == "__main__":
    print(truth_table_count())
