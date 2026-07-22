"""
Project Euler Problem 185: Number Mind
https://projecteuler.net/problem=185

Solve the 16-digit exact-position Master Mind instance.

Answer: 4640261571849533
"""
from itertools import combinations
from math import comb


CLUES = (
    ("5616185650518293", 2), ("3847439647293047", 1),
    ("5855462940810587", 3), ("9742855507068353", 3),
    ("4296849643607543", 3), ("3174248439465858", 1),
    ("4513559094146117", 2), ("7890971548908067", 3),
    ("8157356344118483", 1), ("2615250744386899", 2),
    ("8690095851526254", 3), ("6375711915077050", 1),
    ("6913859173121360", 1), ("6442889055042768", 2),
    ("2321386104303845", 0), ("2326509471271448", 2),
    ("5251583379644322", 2), ("1748270476758276", 3),
    ("4895722652190306", 1), ("3041631117224635", 3),
    ("1841236454324589", 3), ("2659862637316867", 2),
)


def solve_number_mind(clues: tuple[tuple[str, int], ...]) -> str:
    """Propagate digit domains and branch on the tightest clue pattern."""
    guesses = [tuple(map(int, guess)) for guess, _ in clues]
    targets = [target for _, target in clues]
    length = len(guesses[0])

    def search(input_domains: tuple[int, ...]) -> tuple[int, ...] | None:
        domains = list(input_domains)
        if any(domain == 0 for domain in domains):
            return None
        best_branch = None
        while True:
            changed = False
            best_branch = None
            for guess, target in zip(guesses, targets):
                fixed = 0
                possible = []
                for position, digit in enumerate(guess):
                    bit = 1 << digit
                    if domains[position] == bit:
                        fixed += 1
                    elif domains[position] & bit:
                        possible.append(position)
                remaining = target - fixed
                if remaining < 0 or remaining > len(possible):
                    return None
                if remaining == 0:
                    for position in possible:
                        reduced = domains[position] & ~(1 << guess[position])
                        if reduced == 0:
                            return None
                        if reduced != domains[position]:
                            domains[position] = reduced
                            changed = True
                elif remaining == len(possible):
                    for position in possible:
                        forced = 1 << guess[position]
                        if domains[position] != forced:
                            domains[position] = forced
                            changed = True
                else:
                    score = comb(len(possible), remaining)
                    if best_branch is None or score < best_branch[0]:
                        best_branch = score, guess, possible, remaining
            if not changed:
                break

        if all(domain & (domain - 1) == 0 for domain in domains):
            return tuple(domains)
        if best_branch is not None:
            _, guess, possible, remaining = best_branch
            for selected in combinations(possible, remaining):
                selected = set(selected)
                branch = domains.copy()
                for position in possible:
                    bit = 1 << guess[position]
                    branch[position] = bit if position in selected else branch[position] & ~bit
                result = search(tuple(branch))
                if result is not None:
                    return result
        else:
            position = min(
                (index for index, domain in enumerate(domains) if domain & (domain - 1)),
                key=lambda index: domains[index].bit_count(),
            )
            remaining = domains[position]
            while remaining:
                bit = remaining & -remaining
                remaining -= bit
                branch = domains.copy()
                branch[position] = bit
                result = search(tuple(branch))
                if result is not None:
                    return result
        return None

    solution = search((1 << 10) - 1 for _ in range(length))
    return "".join(str(domain.bit_length() - 1) for domain in solution)


if __name__ == "__main__":
    print(solve_number_mind(CLUES))
