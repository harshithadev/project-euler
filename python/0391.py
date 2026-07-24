"""
Project Euler Problem 391: Hopping Game
https://projecteuler.net/problem=391

Find sum(M(n)^3) for 1 <= n <= 1000.

Answer: 61029882288
"""


Mapping = None | int | list[int]


def apply_mapping(mapping: Mapping, state: int) -> int:
    if mapping is None:
        return state
    if isinstance(mapping, int):
        return mapping
    return mapping[state]


def compose(first: Mapping, second: Mapping) -> Mapping:
    if isinstance(first, int):
        return first
    if isinstance(second, int):
        return apply_mapping(first, second)
    if first is None:
        return second
    if second is None:
        return first
    return [first[state] for state in second]


def maximum_winning_move(maximum_move: int) -> int:
    levels = 40
    width = levels + 2
    previous: list[Mapping] = [0] * width
    previous[0] = None
    for offset in range(1, width):
        if offset > maximum_move:
            previous[offset] = 0
        else:
            cutoff = maximum_move - offset
            previous[offset] = [
                state + offset if state <= cutoff else 0
                for state in range(maximum_move + 1)
            ]

    for _ in range(levels):
        current: list[Mapping] = [
            compose(previous[offset], previous[offset + 1])
            for offset in range(width - 1)
        ]
        current.append(0)
        root = current[0]
        if isinstance(root, list) and all(
            value == root[0] for value in root
        ):
            root = root[0]
            current[0] = root
        if isinstance(root, int):
            return root
        previous = current
    raise RuntimeError("the popcount transform did not stabilize")


def hopping_game_sum(limit: int) -> int:
    return sum(
        maximum_winning_move(n) ** 3
        for n in range(1, limit + 1)
    )


if __name__ == "__main__":
    assert maximum_winning_move(2) == 2
    assert maximum_winning_move(7) == 1
    assert maximum_winning_move(20) == 4
    assert hopping_game_sum(20) == 8150
    print(hopping_game_sum(1000))
