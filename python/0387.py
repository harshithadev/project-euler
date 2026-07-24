"""
Project Euler Problem 387: Harshad Numbers
https://projecteuler.net/problem=387

Find the sum of the strong, right-truncatable Harshad primes below 10^14.

Answer: 696067597313468
"""


def is_prime(number: int) -> bool:
    if number < 2:
        return False
    for prime in (2, 3, 5, 7, 11, 13, 17):
        if number % prime == 0:
            return number == prime
    odd_part = number - 1
    shifts = 0
    while odd_part % 2 == 0:
        odd_part //= 2
        shifts += 1
    for base in (2, 3, 5, 7, 11, 13, 17):
        value = pow(base, odd_part, number)
        if value in (1, number - 1):
            continue
        for _ in range(shifts - 1):
            value = value * value % number
            if value == number - 1:
                break
        else:
            return False
    return True


def harshad_prime_sum(maximum_digits: int) -> int:
    harshads = [(digit, digit) for digit in range(1, 10)]
    strong: set[int] = set()
    result = 0
    for _ in range(1, maximum_digits):
        next_harshads = []
        for value, digit_sum in harshads:
            for digit in range(10):
                candidate = 10 * value + digit
                if value in strong and is_prime(candidate):
                    result += candidate
                candidate_sum = digit_sum + digit
                if candidate % candidate_sum == 0:
                    next_harshads.append((candidate, candidate_sum))
                    if is_prime(candidate // candidate_sum):
                        strong.add(candidate)
        harshads = next_harshads
    return result


if __name__ == "__main__":
    assert harshad_prime_sum(4) == 90619
    print(harshad_prime_sum(14))
