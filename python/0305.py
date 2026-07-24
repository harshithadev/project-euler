"""
Project Euler Problem 305: Reflexive Position
https://projecteuler.net/problem=305

Compute sum(f(3^k), k=1..13) in Champernowne's concatenated integer string.

Answer: 18174995535140
"""


def _automaton(pattern: str):
    digits = list(map(int, pattern))
    prefix = [0] * len(digits)
    matched = 0
    for index in range(1, len(digits)):
        while matched and digits[index] != digits[matched]:
            matched = prefix[matched - 1]
        if digits[index] == digits[matched]:
            matched += 1
        prefix[index] = matched
    transitions = [[None] * 10 for _ in digits]
    for state in range(len(digits)):
        for digit in range(10):
            following = state
            while following and digits[following] != digit:
                following = prefix[following - 1]
            if digits[following] == digit:
                following += 1
            occurrence = following == len(digits)
            if occurrence:
                following = prefix[-1]
            transitions[state][digit] = following, occurrence
    return transitions


def _full_numbers_in_prefix(length: int):
    consumed = 0
    digits = 1
    first = 1
    while consumed + 9 * first * digits < length:
        consumed += 9 * first * digits
        digits += 1
        first *= 10
    remaining = length - consumed
    full, partial = divmod(remaining, digits)
    return first + full - 1, partial


def _progression_count(lower, upper, modulus, remainder):
    first = lower + (remainder - lower) % modulus
    return 0 if first > upper else 1 + (upper - first) // modulus


class _PatternCounter:
    def __init__(self, pattern: str):
        self.pattern = pattern
        self.length = len(pattern)
        self.transitions = _automaton(pattern)
        self.powers = [10 ** exponent for exponent in range(30)]
        self.threshold = 1 if self.length == 1 else 10 ** (self.length - 2)
        self.brute = self._brute_prefix(self.threshold)
        self.internal_by_length = self._internal_totals(20)
        self.internal_threshold = self.internal_upto(self.threshold)
        self.boundary_threshold = self.boundary_upto(self.threshold)

    def _brute_prefix(self, limit):
        result = [0] * (limit + 1)
        state = total = 0
        for number in range(1, limit + 1):
            for digit in map(int, str(number)):
                state, found = self.transitions[state][digit]
                total += found
            result[number] = total
        return result

    def _internal_totals(self, maximum_digits):
        totals = [0] * (maximum_digits + 1)
        states = len(self.pattern)
        for digit_count in range(1, maximum_digits + 1):
            counts = [0] * states
            matches = [0] * states
            for digit in range(1, 10):
                state, found = self.transitions[0][digit]
                counts[state] += 1
                matches[state] += found
            for _ in range(1, digit_count):
                next_counts = [0] * states
                next_matches = [0] * states
                for state in range(states):
                    for digit in range(10):
                        following, found = self.transitions[state][digit]
                        next_counts[following] += counts[state]
                        next_matches[following] += (
                            matches[state] + counts[state] * found
                        )
                counts, matches = next_counts, next_matches
            totals[digit_count] = sum(matches)
        return totals

    def internal_upto(self, limit):
        if limit <= 0:
            return 0
        bound_digits = list(map(int, str(limit)))
        total = sum(self.internal_by_length[1:len(bound_digits)])
        states = {(0, True): (1, 0)}
        for position, bound in enumerate(bound_digits):
            following_states = {}
            for (state, tight), (count, matches) in states.items():
                maximum = bound if tight else 9
                minimum = 1 if position == 0 else 0
                for digit in range(minimum, maximum + 1):
                    next_state, found = self.transitions[state][digit]
                    key = (next_state, tight and digit == maximum)
                    old_count, old_matches = following_states.get(key, (0, 0))
                    following_states[key] = (
                        old_count + count,
                        old_matches + matches + count * found,
                    )
            states = following_states
        return total + sum(matches for _, matches in states.values())

    def boundary_upto(self, limit):
        if self.length == 1 or limit <= 1:
            return 0
        total = 0
        maximum_digits = len(str(limit - 1))
        for left_length in range(1, self.length):
            suffix = self.pattern[:left_length]
            prefix = self.pattern[left_length:]
            if prefix[0] == "0":
                continue
            suffix_value = int(suffix)
            prefix_length = self.length - left_length
            prefix_value = int(prefix)
            modulus = 10 ** left_length
            for digits in range(1, maximum_digits + 1):
                lower = 1 if digits == 1 else 10 ** (digits - 1)
                upper = min(limit - 1, 10 ** digits - 2)
                if upper < lower or digits < prefix_length:
                    continue
                next_lower = prefix_value * 10 ** (digits - prefix_length)
                next_upper = (prefix_value + 1) * 10 ** (
                    digits - prefix_length
                ) - 1
                lower = max(lower, next_lower - 1)
                upper = min(upper, next_upper - 1)
                if lower <= upper:
                    total += _progression_count(
                        lower, upper, modulus, suffix_value,
                    )
            if suffix == "9" * left_length:
                required = "1" + "0" * (prefix_length - 1)
                if prefix == required:
                    minimum_digits = max(1, prefix_length - 1)
                    maximum = len(str(limit)) - 1
                    total += max(0, maximum - minimum_digits + 1)
        return total

    def full_concat_count(self, limit):
        if limit <= self.threshold:
            return self.brute[limit]
        return (
            self.brute[-1]
            + self.internal_upto(limit) - self.internal_threshold
            + self.boundary_upto(limit) - self.boundary_threshold
        )

    def prefix_count(self, length):
        full, partial = _full_numbers_in_prefix(length)
        count = self.full_concat_count(full)
        if not partial:
            return count
        tail = ""
        number = full
        while len(tail) < self.length - 1 and number:
            tail = str(number) + tail
            number -= 1
        tail = tail[-(self.length - 1):] if self.length > 1 else ""
        extension = str(full + 1)[:partial]
        state = added = 0
        for index, digit in enumerate(map(int, tail + extension)):
            state, found = self.transitions[state][digit]
            if found and index >= len(tail):
                added += 1
        return count + added

    def occurrence_position(self, occurrence):
        lower, upper = 1, 1
        while self.prefix_count(upper + self.length - 1) < occurrence:
            upper *= 2
        while lower < upper:
            middle = (lower + upper) // 2
            if self.prefix_count(middle + self.length - 1) >= occurrence:
                upper = middle
            else:
                lower = middle + 1
        return lower


def reflexive_position(number: int) -> int:
    return _PatternCounter(str(number)).occurrence_position(number)


if __name__ == "__main__":
    print(sum(reflexive_position(3 ** exponent)
              for exponent in range(1, 14)))
