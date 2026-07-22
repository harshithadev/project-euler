"""
Project Euler Problem 220: Heighway Dragon
https://projecteuler.net/problem=220

Find the position after 10^12 forward steps in D_50.

Answer: 139776,963904
"""
from functools import lru_cache


def expansion(symbol: str, level: int) -> tuple:
    if level == 0:
        return ()
    if symbol == "a":
        return (("a", level - 1), "R", ("b", level - 1), "F", "R")
    return ("L", "F", ("a", level - 1), "L", ("b", level - 1))


def apply_relative(
    x: int, y: int, direction: int, dx: int, dy: int, turn: int
) -> tuple[int, int, int]:
    for _ in range(direction % 4):
        dx, dy = dy, -dx
    return x + dx, y + dy, (direction + turn) % 4


@lru_cache(maxsize=None)
def macro_effect(symbol: str, level: int) -> tuple[int, int, int, int]:
    x = y = direction = forward_steps = 0
    for token in expansion(symbol, level):
        if isinstance(token, tuple):
            dx, dy, turn, steps = macro_effect(*token)
            x, y, direction = apply_relative(x, y, direction, dx, dy, turn)
            forward_steps += steps
        elif token == "F":
            x, y, direction = apply_relative(x, y, direction, 0, 1, 0)
            forward_steps += 1
        elif token == "L":
            direction = (direction - 1) % 4
        else:
            direction = (direction + 1) % 4
    return x, y, direction, forward_steps


def dragon_position(order: int, steps: int) -> tuple[int, int]:
    x = y = direction = 0

    def process(tokens: tuple, remaining: int) -> int:
        nonlocal x, y, direction
        for token in tokens:
            if remaining == 0:
                break
            if isinstance(token, tuple):
                dx, dy, turn, macro_steps = macro_effect(*token)
                if macro_steps <= remaining:
                    x, y, direction = apply_relative(
                        x, y, direction, dx, dy, turn
                    )
                    remaining -= macro_steps
                else:
                    remaining = process(expansion(*token), remaining)
            elif token == "F":
                x, y, direction = apply_relative(x, y, direction, 0, 1, 0)
                remaining -= 1
            elif token == "L":
                direction = (direction - 1) % 4
            else:
                direction = (direction + 1) % 4
        return remaining

    process(("F", ("a", order)), steps)
    return x, y


if __name__ == "__main__":
    print(*dragon_position(50, 10 ** 12), sep=",")
