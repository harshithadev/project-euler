"""
Project Euler Problem 413: One-child Numbers
https://projecteuler.net/problem=413

Find F(10^19).

Answer: 3079418648040719
"""


def valuation(number: int, prime: int) -> int:
    result = 0
    while number % prime == 0:
        number //= prime
        result += 1
    return result


def ternary_tables(size: int):
    total = 3 ** size
    powers = [3 ** index for index in range(size)]
    values = [[0] * size for _ in range(total)]
    increments = [[0] * size for _ in range(total)]
    for code in range(total):
        remaining = code
        for index in range(size):
            values[code][index] = remaining % 3
            remaining //= 3
            increments[code][index] = (
                code + (values[code][index] < 2) * powers[index]
            )
    return values, increments


def coprime_one_child_count(digits: int) -> int:
    inverse_ten = pow(10, -1, digits)
    weights = [0, inverse_ten]
    for _ in range(2, digits + 1):
        weights.append(weights[-1] * inverse_ten % digits)
    digit_deltas = []
    for position in range(digits):
        multiplicities = {}
        available = range(1, 10) if position == 0 else range(10)
        for digit in available:
            delta = digit * weights[position + 1] % digits
            multiplicities[delta] = (
                multiplicities.get(delta, 0) + 1
            )
        digit_deltas.append(tuple(multiplicities.items()))

    no_collision = {1 << 5: 1}
    one_collision = {}
    for position in range(digits):
        following_zero = {}
        following_one = {}
        for key, ways in no_collision.items():
            mask, remainder = key >> 5, key & 31
            for delta, multiplicity in digit_deltas[position]:
                next_remainder = (remainder + delta) % digits
                bit = 1 << next_remainder
                next_key = (
                    ((mask | bit) << 5) | next_remainder
                )
                target = (
                    following_one if mask & bit
                    else following_zero
                )
                target[next_key] = (
                    target.get(next_key, 0)
                    + ways * multiplicity
                )
        for key, ways in one_collision.items():
            mask, remainder = key >> 5, key & 31
            for delta, multiplicity in digit_deltas[position]:
                next_remainder = (remainder + delta) % digits
                bit = 1 << next_remainder
                if mask & bit:
                    continue
                next_key = (
                    ((mask | bit) << 5) | next_remainder
                )
                following_one[next_key] = (
                    following_one.get(next_key, 0)
                    + ways * multiplicity
                )
        no_collision, one_collision = (
            following_zero, following_one
        )
    return sum(one_collision.values())


def noncoprime_one_child_count(digits: int) -> int:
    two_power = valuation(digits, 2)
    five_power = valuation(digits, 5)
    terminal_modulus = 2 ** two_power * 5 ** five_power
    coprime_modulus = digits // terminal_modulus
    suffix_length = max(two_power, five_power)
    values, increments = ternary_tables(
        max(coprime_modulus, 1)
    )
    weights = [0] * (digits + 1)
    if coprime_modulus > 1:
        inverse_ten = pow(10, -1, coprime_modulus)
        weights[1] = inverse_ten
        for index in range(2, digits + 1):
            weights[index] = (
                weights[index - 1] * inverse_ten
                % coprime_modulus
            )

    if suffix_length == 1:
        states = [dict() for _ in range(3)]
        states[0][(increments[0][0], 0)] = 1
        for position in range(1, digits + 1):
            following = [dict() for _ in range(3)]
            available = (
                range(1, 10) if position == 1 else range(10)
            )
            for child_count in range(3):
                for (code, quotient), ways in states[
                    child_count
                ].items():
                    for digit in available:
                        next_quotient = (
                            (quotient + digit * weights[position])
                            % coprime_modulus
                            if coprime_modulus > 1 else 0
                        )
                        new_children = (
                            values[code][next_quotient]
                            if digit % terminal_modulus == 0 else 0
                        )
                        total_children = min(
                            2, child_count + new_children
                        )
                        next_code = increments[code][next_quotient]
                        key = next_code, next_quotient
                        following[total_children][key] = (
                            following[total_children].get(key, 0)
                            + ways
                        )
            states = following
        return sum(states[1].values())

    decimal_modulus = 10 ** suffix_length
    next_suffix = [
        [
            (suffix * 10 + digit) % decimal_modulus
            for digit in range(10)
        ]
        for suffix in range(decimal_modulus)
    ]
    short_masks = [0] * decimal_modulus
    long_divisible = [False] * decimal_modulus
    for suffix in range(decimal_modulus):
        long_divisible[suffix] = (
            suffix % terminal_modulus == 0
        )
        for length in range(1, suffix_length):
            if (
                suffix % (10 ** length)
            ) % terminal_modulus == 0:
                short_masks[suffix] |= 1 << (length - 1)

    states = [dict() for _ in range(3)]
    states[0][(0, (0,), 0)] = 1
    for position in range(1, digits + 1):
        following = [dict() for _ in range(3)]
        available = (
            range(1, 10) if position == 1 else range(10)
        )
        for child_count in range(3):
            for (
                code, recent, suffix
            ), ways in states[child_count].items():
                current_quotient = recent[-1]
                maximum_short = min(suffix_length - 1, position)
                for digit in available:
                    next_quotient = (
                        (
                            current_quotient
                            + digit * weights[position]
                        ) % coprime_modulus
                        if coprime_modulus > 1 else 0
                    )
                    new_suffix = next_suffix[suffix][digit]
                    mask = short_masks[new_suffix]
                    new_children = 0
                    for length in range(1, maximum_short + 1):
                        if (
                            mask & (1 << (length - 1))
                            and recent[-length] == next_quotient
                        ):
                            new_children += 1
                    if (
                        position >= suffix_length
                        and long_divisible[new_suffix]
                    ):
                        new_children += values[code][next_quotient]
                    total_children = min(
                        2, child_count + min(2, new_children)
                    )
                    next_recent = recent + (next_quotient,)
                    next_code = code
                    if len(next_recent) > suffix_length - 1:
                        next_code = increments[
                            next_code
                        ][next_recent[0]]
                        next_recent = next_recent[1:]
                    key = next_code, next_recent, new_suffix
                    following[total_children][key] = (
                        following[total_children].get(key, 0)
                        + ways
                    )
        states = following
    return sum(states[1].values())


def one_child_count(digits: int) -> int:
    if digits == 1:
        return 9
    if digits % 2 and digits % 5:
        return coprime_one_child_count(digits)
    return noncoprime_one_child_count(digits)


def one_child_below_power(maximum_digits: int) -> int:
    return sum(
        one_child_count(digits)
        for digits in range(1, maximum_digits + 1)
    )


if __name__ == "__main__":
    assert one_child_below_power(1) == 9
    assert one_child_below_power(3) == 389
    assert one_child_below_power(7) == 277674
    print(one_child_below_power(19))
