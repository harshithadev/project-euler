"""
Project Euler Problem 289: Eulerian Cycles
https://projecteuler.net/problem=289

Count non-crossing Eulerian cycles on E(6,10), modulo 10^10.

Answer: 6567944538
"""
from collections import defaultdict


MODULUS = 10 ** 10
NONCROSSING_PARTITIONS = (
    1111, 1114, 1133, 1134, 1131, 1211, 1214,
    1221, 1222, 1224, 1231, 1232, 1233, 1234,
)


def _canonical(state: int) -> int:
    if state == 0:
        return 0
    labels = {}
    following = 0
    result = 0
    index = 0
    while state >> (4 * index):
        label = (state >> (4 * index)) & 15
        if label not in labels:
            labels[label] = following
            following += 1
        result |= labels[label] << (4 * index)
        index += 1
    return result


def _replace_label(state: int, source: int, destination: int,
                   frontier_size: int) -> int:
    for index in range(frontier_size + 4):
        if (state >> (4 * index)) & 15 == source:
            state ^= (source ^ destination) << (4 * index)
    return state


def _label_count(state: int, label: int, frontier_size: int) -> int:
    count = 0
    for _ in range(frontier_size + 4):
        count += (state & 15) == label
        state >>= 4
    return count


def _successors(state: int, row: int, boundary: bool,
                frontier_size: int, final: bool):
    get_label = lambda index: (state >> (4 * index)) & 15
    new_label = 0 if boundary else 15
    colors = [get_label(row), get_label(row + 1),
              get_label(row + 2), new_label]
    successors = []

    for partition in NONCROSSING_PARTITIONS:
        blocks = (
            partition // 1000 - 1,
            partition // 100 % 10 - 1,
            partition // 10 % 10 - 1,
            partition % 10 - 1,
        )
        valid = True
        for left in range(4):
            if colors[left] == 0:
                for right in range(4):
                    if (colors[right] == 0) != (blocks[left] == blocks[right]):
                        valid = False
                        break
            if not valid:
                break
        if not valid:
            continue

        candidate = (state << 4) | new_label
        for index in range(4):
            if index == blocks[index]:
                continue
            source = (new_label if index == 3 else
                      (candidate >> (4 * (row + index + 1))) & 15)
            destination = (
                candidate >> (4 * (row + blocks[index] + 1))
            ) & 15
            if source == 0:
                continue
            if destination == 0 or source == destination:
                valid = False
                break
            candidate = _replace_label(
                candidate, source, destination, frontier_size,
            )
        if not valid:
            continue

        inserted = candidate & 15
        candidate >>= 4
        removed = (candidate >> (4 * (row + 1))) & 15
        if (_label_count(candidate, removed, frontier_size) > 1
                or removed == inserted or final):
            candidate ^= (inserted ^ removed) << (4 * (row + 1))
            if row == frontier_size:
                candidate <<= 4
            successors.append(_canonical(candidate))
    return successors


def eulerian_cycle_count(width: int, height: int,
                         modulus: int = MODULUS) -> int:
    if width > height:
        width, height = height, width
    counts = {0: 1}
    cache = {}
    for column in range(height + 1):
        for row in range(width + 1):
            final = column == height and row == width
            boundary = column == height or row == width
            following = defaultdict(int)
            for state, ways in counts.items():
                key = (state, row, boundary, final)
                successors = cache.get(key)
                if successors is None:
                    successors = _successors(
                        state, row, boundary, width, final,
                    )
                    cache[key] = successors
                for successor in successors:
                    following[successor] = (
                        following[successor] + ways
                    ) % modulus
            counts = following
    return counts.get(0, 0)


if __name__ == "__main__":
    print(eulerian_cycle_count(6, 10))
