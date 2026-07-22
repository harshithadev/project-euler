"""
Project Euler Problem 105: Special Subset Sums: Testing
https://projecteuler.net/problem=105

Identify all special sum sets in the supplied file and add their elements.

Answer: 73702
"""
from pathlib import Path

SETS_FILE = Path(__file__).resolve().parent.parent / "data" / "0105_sets.txt"


def is_special_sum_set(values: list[int]) -> bool:
    values.sort()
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


def special_sum_set_total() -> int:
    total = 0
    for line in SETS_FILE.read_text().splitlines():
        values = list(map(int, line.split(",")))
        if is_special_sum_set(values):
            total += sum(values)
    return total


if __name__ == "__main__":
    print(special_sum_set_total())
