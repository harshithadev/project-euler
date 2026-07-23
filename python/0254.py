"""
Project Euler Problem 254: Sums of Digit Factorials
https://projecteuler.net/problem=254

For g(i), the least n whose digit-factorial sum has digit sum i, find
sum(sg(i), i=1..150), where sg is the digit sum of g.

Answer: 8184523820510
"""
from array import array


FACTORIALS = [1] * 10
for digit in range(2, 10):
    FACTORIALS[digit] = digit * FACTORIALS[digit - 1]
NINE_FACTORIAL = FACTORIALS[9]


def digit_sum(number: int) -> int:
    total = 0
    while number:
        number, digit = divmod(number, 10)
        total += digit
    return total


def digit_factorial_sum(number: int) -> int:
    total = 0
    while number:
        number, digit = divmod(number, 10)
        total += FACTORIALS[digit]
    return total


def smallest_number_with_digit_sum(total: int) -> int:
    nines, leading = divmod(total, 9)
    if leading == 0:
        return int("9" * nines)
    return int(str(leading) + "9" * nines)


def low_digit_sums(limit: int) -> array:
    sums = array("B", [0]) * (limit + 1)
    for number in range(1, limit + 1):
        sums[number] = sums[number // 10] + number % 10
    return sums


def factoradic_remainders() -> tuple[
    list[list[int]], list[bytearray], bytearray, bytearray
]:
    # For k=q*9!+r, the smallest number with factorial-digit sum k has q
    # copies of 9.  The remaining digits are the factoradic digits of r.
    counts = [bytearray(NINE_FACTORIAL) for _ in range(9)]
    lengths = bytearray(NINE_FACTORIAL)
    digit_sums = bytearray(NINE_FACTORIAL)
    packed_buckets: list[list[int]] = [[] for _ in range(9)]

    for remainder in range(NINE_FACTORIAL):
        value = remainder
        digit_counts = [0] * 9
        for digit in range(8, 0, -1):
            digit_counts[digit], value = divmod(value, FACTORIALS[digit])
            counts[digit][remainder] = digit_counts[digit]

        length = sum(digit_counts)
        remainder_digit_sum = sum(
            digit * digit_counts[digit] for digit in range(1, 9)
        )
        lengths[remainder] = length
        digit_sums[remainder] = remainder_digit_sum

        # For equal q, numerical order is length first and then prefers more
        # copies of each smaller digit.  Pack that sort key above 19 remainder bits.
        code = length
        for digit in range(1, 9):
            code = code * 9 + 8 - digit_counts[digit]
        packed_buckets[remainder % 9].append((code << 19) | remainder)

    mask = (1 << 19) - 1
    buckets = []
    for packed in packed_buckets:
        packed.sort()
        buckets.append([item & mask for item in packed])
    return buckets, counts, lengths, digit_sums


def sum_smallest_digit_sums(limit: int) -> int:
    decimal_sums = low_digit_sums(1_000_000 + NINE_FACTORIAL - 1)
    buckets, counts, lengths, remainder_digit_sums = factoradic_remainders()
    total = 0

    for target in range(1, limit + 1):
        minimum_k = smallest_number_with_digit_sum(target)
        minimum_nines = minimum_k // NINE_FACTORIAL
        best_key = None
        best_digit_sum = None

        # digit_sum(k) == k (mod 9), and q*9! vanishes modulo 9.
        for extra_nines in range(37):
            nines = minimum_nines + extra_nines
            if best_key is not None and nines >= best_key[0]:
                break

            base = nines * NINE_FACTORIAL
            high, low = divmod(base, 1_000_000)
            needed_without_carry = target - digit_sum(high)
            needed_with_carry = target - digit_sum(high + 1)
            if not 0 <= needed_without_carry <= 54:
                needed_without_carry = -1
            if not 0 <= needed_with_carry <= 54:
                needed_with_carry = -1

            chosen_remainder = -1
            for remainder in buckets[target % 9]:
                low_part = low + remainder
                if low_part < 1_000_000:
                    if decimal_sums[low_part] == needed_without_carry:
                        chosen_remainder = remainder
                        break
                elif decimal_sums[low_part - 1_000_000] == needed_with_carry:
                    chosen_remainder = remainder
                    break
            if chosen_remainder < 0:
                continue

            key = (
                nines + lengths[chosen_remainder],
                *(-counts[digit][chosen_remainder] for digit in range(1, 9)),
                -nines,
            )
            if best_key is None or key < best_key:
                best_key = key
                best_digit_sum = (
                    remainder_digit_sums[chosen_remainder] + 9 * nines
                )

        if best_digit_sum is None:
            raise AssertionError(f"no g({target}) candidate found")
        total += best_digit_sum
    return total


if __name__ == "__main__":
    print(sum_smallest_digit_sums(150))
