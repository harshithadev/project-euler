"""
Project Euler Problem 244: Sliders
https://projecteuler.net/problem=244

Find every shortest path between the given red/blue slider configurations
and sum their checksums.

Answer: 96356848
"""
from collections import defaultdict, deque


START = ".rbbrrbbrrbbrrbb"
TARGET = ".brbbrbrrbrbbrbr"
CHECKSUM_MODULUS = 100_000_007


def moves(state: str) -> list[tuple[str, str]]:
    blank = state.index(".")
    row, column = divmod(blank, 4)
    candidates = []
    # The letter describes the tile's motion, opposite the blank's motion.
    for letter, other, allowed in (
        ("L", blank + 1, column < 3),
        ("R", blank - 1, column > 0),
        ("U", blank + 4, row < 3),
        ("D", blank - 4, row > 0),
    ):
        if allowed:
            board = list(state)
            board[blank], board[other] = board[other], board[blank]
            candidates.append(("".join(board), letter))
    return candidates


def shortest_move_sequences(start: str, target: str) -> list[str]:
    distances = {start: 0}
    predecessors: dict[str, list[tuple[str, str]]] = defaultdict(list)
    queue = deque([start])
    target_distance = None

    while queue:
        state = queue.popleft()
        distance = distances[state]
        if target_distance is not None and distance >= target_distance:
            continue
        for next_state, letter in moves(state):
            if next_state not in distances:
                distances[next_state] = distance + 1
                queue.append(next_state)
            if distances[next_state] == distance + 1:
                predecessors[next_state].append((state, letter))
            if next_state == target:
                target_distance = distance + 1

    sequences = []

    def reconstruct(state: str, reversed_moves: str) -> None:
        if state == start:
            sequences.append(reversed_moves[::-1])
            return
        for previous, letter in predecessors[state]:
            reconstruct(previous, reversed_moves + letter)

    reconstruct(target, "")
    return sequences


def checksum(sequence: str) -> int:
    value = 0
    for letter in sequence:
        value = (value * 243 + ord(letter)) % CHECKSUM_MODULUS
    return value


def shortest_path_checksum_sum(start: str = START, target: str = TARGET) -> int:
    return sum(checksum(sequence) for sequence in shortest_move_sequences(start, target))


if __name__ == "__main__":
    print(shortest_path_checksum_sum())
