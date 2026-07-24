"""
Project Euler Problem 300: Protein Folding
https://projecteuler.net/problem=300

Find the exact average optimal H-H contact count for proteins of length 15.

Answer: 8.0540771484375
"""


def _contact_maps(length: int):
    pair_index = [[-1] * length for _ in range(length)]
    index = 0
    for left in range(length):
        for right in range(left + 1, length):
            pair_index[left][right] = index
            index += 1

    occupied = {(0, 0): 0, (1, 0): 1}
    maps = set()

    def extend(residue, x, y, contacts):
        if residue == length - 1:
            if y >= 0:
                maps.add(contacts)
            return
        following = residue + 1
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            point = (x + dx, y + dy)
            if point in occupied:
                continue
            occupied[point] = following
            next_contacts = contacts
            for neighbour in ((point[0] + 1, point[1]),
                              (point[0] - 1, point[1]),
                              (point[0], point[1] + 1),
                              (point[0], point[1] - 1)):
                previous = occupied.get(neighbour)
                if previous is not None and following - previous > 1:
                    next_contacts |= 1 << pair_index[previous][following]
            extend(following, point[0], point[1], next_contacts)
            del occupied[point]

    extend(1, 1, 0, 0)
    return maps


def _position_bitset(length: int, position: int) -> int:
    run = 1 << position
    width = 2 * run
    pattern = ((1 << run) - 1) << run
    repeats = (1 << length) // width
    series = ((1 << (repeats * width)) - 1) // ((1 << width) - 1)
    return pattern * series


def _bit_sliced_sum(bitsets, bits):
    result = [0] * bits
    for bitset in bitsets:
        carry = bitset
        for index in range(bits):
            result[index], carry = result[index] ^ carry, result[index] & carry
            if not carry:
                break
    return result


def _add(left, right, bits):
    result = [0] * bits
    carry = 0
    for index in range(bits):
        a = left[index] if index < len(left) else 0
        b = right[index] if index < len(right) else 0
        result[index] = a ^ b ^ carry
        carry = (a & b) | (a & carry) | (b & carry)
    return result


def _maximum(left, right, bits, mask):
    right_greater = 0
    equal = mask
    for index in range(bits - 1, -1, -1):
        right_greater |= equal & right[index] & (mask ^ left[index])
        equal &= mask ^ (left[index] ^ right[index])
    choose_left = mask ^ right_greater
    return [(left[index] & choose_left) | (right[index] & right_greater)
            for index in range(bits)]


def total_optimal_contacts(length: int) -> int:
    maps = _contact_maps(length)
    protein_count = 1 << length
    all_proteins = (1 << protein_count) - 1
    polar = [_position_bitset(length, position)
             for position in range(length)]

    pairs = []
    consecutive = []
    pair_number = 0
    for left in range(length):
        for right in range(left + 1, length):
            both_hydrophobic = all_proteins & ~(polar[left] | polar[right])
            pairs.append(both_hydrophobic)
            if right == left + 1:
                consecutive.append(both_hydrophobic)
            pair_number += 1

    maximum_contacts = max((contact_map.bit_count()
                            for contact_map in maps), default=0)
    total_bits = (length + maximum_contacts).bit_length()
    direct = _bit_sliced_sum(consecutive, total_bits)
    best = direct[:]
    for contact_map in maps:
        edges = []
        while contact_map:
            bit = contact_map & -contact_map
            edges.append(pairs[bit.bit_length() - 1])
            contact_map ^= bit
        extra = _bit_sliced_sum(edges, total_bits)
        candidate = _add(direct, extra, total_bits)
        best = _maximum(best, candidate, total_bits, all_proteins)
    return sum((1 << index) * bitset.bit_count()
               for index, bitset in enumerate(best))


def optimal_contact_average(length: int) -> str:
    numerator = total_optimal_contacts(length)
    scaled = numerator * 5 ** length
    denominator = 10 ** length
    whole, fraction = divmod(scaled, denominator)
    return f"{whole}.{fraction:0{length}d}".rstrip("0").rstrip(".")


if __name__ == "__main__":
    print(optimal_contact_average(15))
