"""
Project Euler Problem 506: Clock Sequence
https://projecteuler.net/problem=506

Find S(10^14) modulo 123454321.

Answer: 18934502
"""


MODULUS = 123454321
DIGITS = (1, 2, 3, 4, 3, 2)


def power_sums(base, count):
    if count == 0:
        return 1, 0, 0
    if count % 2:
        power, total, indexed = power_sums(base, count - 1)
        return (
            power * base % MODULUS,
            (total + power) % MODULUS,
            (indexed + (count - 1) * power) % MODULUS,
        )
    power, total, indexed = power_sums(base, count // 2)
    half = count // 2
    return (
        power * power % MODULUS,
        total * (1 + power) % MODULUS,
        (
            indexed * (1 + power)
            + power * half * total
        )
        % MODULUS,
    )


def brute_prefix(limit):
    position = total = 0
    for digit_sum in range(1, limit + 1):
        current_sum = value = 0
        while current_sum < digit_sum:
            digit = DIGITS[position]
            position = (position + 1) % 6
            current_sum += digit
            value = (10 * value + digit) % MODULUS
        total = (total + value) % MODULUS
    return total, position


def clock_sum(limit):
    small_limit = min(limit, 14)
    answer, position = brute_prefix(small_limit)
    if limit <= 14:
        return answer
    sequence = []
    for offset in range(15):
        target = 15 + offset
        best = None
        prefix_sum = prefix_value = 0
        block_value = 0
        for length in range(1, 7):
            digit = DIGITS[(position + length - 1) % 6]
            prefix_sum += digit
            prefix_value = prefix_value * 10 + digit
            block_value = block_value * 10 + digit
            if prefix_sum % 15 == target % 15:
                key = 5 * length - 2 * prefix_sum
                if best is None or key < best[0]:
                    best = key, length, prefix_sum, prefix_value
        _, length, prefix_sum, prefix_value = best
        sequence.append(
            (target, length, prefix_sum, block_value, prefix_value)
        )
        position = (position + length) % 6

    terms = limit - 14
    cycles, remainder = divmod(terms, 15)
    base = pow(10, 6, MODULUS)
    _, geometric, indexed = power_sums(base, cycles)
    if cycles <= 1:
        nested = 0
    else:
        _, partial, partial_indexed = power_sums(base, cycles - 1)
        nested = ((cycles - 1) * partial - partial_indexed) % MODULUS
    powers_ten = [pow(10, length, MODULUS) for length in range(7)]
    for target, length, prefix_sum, block, prefix_value in sequence:
        initial_blocks = (target - prefix_sum) // 15
        initial_power, initial_geometric, _ = power_sums(
            base, initial_blocks
        )
        summed_geometric = (
            cycles * initial_geometric + initial_power * nested
        ) % MODULUS
        answer += (
            block * powers_ten[length] * summed_geometric
            + prefix_value * cycles
        )
        answer %= MODULUS
    for target, length, prefix_sum, block, prefix_value in sequence[:remainder]:
        initial_blocks = (target - prefix_sum) // 15
        initial_power, initial_geometric, _ = power_sums(
            base, initial_blocks
        )
        value_geometric = (
            initial_geometric + initial_power * geometric
        ) % MODULUS
        answer += (
            block * powers_ten[length] * value_geometric + prefix_value
        )
        answer %= MODULUS
    return answer


if __name__ == "__main__":
    assert clock_sum(11) == 36120
    assert clock_sum(1000) == 18232686
    print(clock_sum(10**14))
