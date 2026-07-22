"""
Project Euler Problem 103: Special Subset Sums: Optimum
https://projecteuler.net/problem=103

Find the set string for the optimum seven-element special sum set.

Answer: 20313839404245
"""
from itertools import product


def is_special_sum_set(values: tuple[int, ...]) -> bool:
    """For sorted positive values, test the size/sum inequality at its extreme
    cases and build subset sums incrementally to reject any equality."""
    size = len(values)
    if any(sum(values[:count + 1]) <= sum(values[-count:]) for count in range(1, (size + 1) // 2)):
        return False
    subset_sums = {0}
    for value in values:
        added = {total + value for total in subset_sums}
        if subset_sums & added:
            return False
        subset_sums |= added
    return True


def optimum_set_string() -> str:
    """Search the tight neighbourhood of the problem's next-row construction;
    a +/-3 range contains the optimum while testing all nearby improvements."""
    estimate = (20, 31, 38, 39, 40, 42, 45)
    best = estimate
    best_sum = sum(best)
    ranges = [range(value - 3, value + 4) for value in estimate]
    for candidate in product(*ranges):
        if any(left >= right for left, right in zip(candidate, candidate[1:])):
            continue
        candidate_sum = sum(candidate)
        if candidate_sum >= best_sum:
            continue
        if is_special_sum_set(candidate):
            best, best_sum = candidate, candidate_sum
    return "".join(map(str, best))


if __name__ == "__main__":
    print(optimum_set_string())
