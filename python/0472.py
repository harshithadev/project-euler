"""
Project Euler Problem 472: Comfortable Distance II
https://projecteuler.net/problem=472

Find the last eight digits of sum(f(N), 1 <= N <= 10^12).

Answer: 73811586
"""


MODULUS = 10**8


def edge_occupants(length):
    if length <= 0:
        return 0
    shifted = length + 1
    power = 1 << (shifted.bit_length() - 1)
    return max(power // 2, shifted - power)


def brute_f(seats):
    if seats <= 2:
        return seats
    edge = edge_occupants(seats - 2)
    middle = seats - 3
    values = [
        edge_occupants(left) + edge_occupants(middle - left)
        for left in range(middle + 1)
    ]
    maximum = max(edge, max(values))
    return (2 if edge == maximum else 0) + values.count(maximum)


BASE = 64
BASE_VALUES = [0] + [brute_f(value) for value in range(1, BASE + 1)]
BASE_SUMS = [0]
for value in BASE_VALUES[1:]:
    BASE_SUMS.append(BASE_SUMS[-1] + value)


def f(seats):
    if seats <= BASE:
        return BASE_VALUES[seats]
    power = 1 << (seats.bit_length() - 1)
    half = power // 2
    if seats >= power + half:
        offset = seats - power - half
        middle = half // 2
        if offset == 0:
            return 4
        if offset <= middle:
            return 2 * offset
        if offset == middle + 1:
            return 3 * middle + 3
        return half + 4 - offset

    offset = seats - power
    result = f(seats - half)
    if half.bit_length() - 1 >= 4 and offset >= 3 * half // 4 + 1:
        result += half - offset
    return result


def eleven_block(half, length):
    if length <= 0:
        return 0
    middle = half // 2
    total = 4
    length -= 1
    take = min(middle, length)
    total += take * (take + 1)
    length -= take
    if not length:
        return total
    total += 3 * middle + 3
    length -= 1
    return total + length * (2 * (middle + 2) - length + 1) // 2


SUM_CACHE = {}


def prefix_sum(limit):
    if limit <= BASE:
        return BASE_SUMS[limit] % MODULUS
    if limit in SUM_CACHE:
        return SUM_CACHE[limit]
    power = 1 << (limit.bit_length() - 1)
    half = power // 2
    split = power + half
    result = prefix_sum(power - 1)

    if limit < split:
        offset = limit - power
        result += prefix_sum(half + offset) - prefix_sum(half - 1)
        threshold = 3 * half // 4 + 1
        if half.bit_length() - 1 >= 4 and offset >= threshold:
            count = offset - threshold + 1
            result += count * half - (threshold + offset) * count // 2
    else:
        ten_sum = prefix_sum(power - 1) - prefix_sum(half - 1)
        if half.bit_length() - 1 >= 4:
            tail = half // 4 - 1
            ten_sum += tail * (tail + 1) // 2
        else:
            ten_sum = sum(brute_f(value) for value in range(power, split))
        result += ten_sum + eleven_block(half, limit - split + 1)

    SUM_CACHE[limit] = result % MODULUS
    return SUM_CACHE[limit]


if __name__ == "__main__":
    assert f(15) == 9
    assert f(20) == 6
    assert f(500) == 16
    assert prefix_sum(20) == 83
    assert prefix_sum(500) == 13343
    print(f"{prefix_sum(10**12):08d}")
