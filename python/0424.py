"""
Project Euler Problem 424: Kakuro
https://projecteuler.net/problem=424

Solve the 200 official cryptic Kakuro puzzles and sum their answers.

Answer: 1059760019628
"""

from base64 import b64decode
from collections import defaultdict, deque
from dataclasses import dataclass
from gzip import decompress
from itertools import permutations


# The official 0424_kakuro200.txt resource, gzip-compressed and base64
# encoded so this solution is self-contained and works offline.
PUZZLE_DATA = """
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
"""

ALL_DIGITS = (1 << 10) - 1
NONZERO_DIGITS = ALL_DIGITS - 1
PERMUTATIONS = {
    length: defaultdict(list) for length in range(1, 7)
}
for length in range(1, 7):
    for values in permutations(range(1, 10), length):
        PERMUTATIONS[length][sum(values)].append(values)


@dataclass(frozen=True)
class Run:
    cells: tuple[int, ...]
    letters: tuple[int, ...]
    involved: tuple[int, ...]


def puzzle_lines() -> list[str]:
    encoded = "".join(PUZZLE_DATA.split())
    return decompress(b64decode(encoded)).decode().splitlines()


def tokens(line: str) -> list[str]:
    result, current = [], []
    depth = 0
    for character in line:
        if character == "," and depth == 0:
            result.append("".join(current))
            current = []
        else:
            depth += character == "("
            depth -= character == ")"
            current.append(character)
    result.append("".join(current))
    return result


def build_problem(line: str):
    parts = tokens(line)
    size = int(parts[0])
    grid = []
    domains = [ALL_DIGITS] * 10
    cell_variables = {}
    next_variable = 10
    for index, part in enumerate(parts[1:]):
        if part == "O":
            grid.append(("white", None))
            cell_variables[divmod(index, size)] = next_variable
            domains.append(NONZERO_DIGITS)
            next_variable += 1
        elif len(part) == 1 and "A" <= part <= "J":
            variable = ord(part) - ord("A")
            grid.append(("white", variable))
            cell_variables[divmod(index, size)] = variable
            domains[variable] &= NONZERO_DIGITS
        elif part.startswith("("):
            clues = {
                clue[0]: clue[1:]
                for clue in part[1:-1].split(",")
            }
            grid.append(("clue", clues))
        else:
            grid.append(("blocked", None))
    runs = []
    for row in range(size):
        for column in range(size):
            kind, clues = grid[row * size + column]
            if kind != "clue":
                continue
            for direction, code in clues.items():
                delta_row, delta_column = (
                    (0, 1) if direction == "h" else (1, 0)
                )
                next_row = row + delta_row
                next_column = column + delta_column
                cells = []
                while (
                    next_row < size
                    and next_column < size
                    and grid[next_row * size + next_column][0]
                    == "white"
                ):
                    cells.append(cell_variables[
                        (next_row, next_column)
                    ])
                    next_row += delta_row
                    next_column += delta_column
                letters = tuple(
                    ord(letter) - ord("A") for letter in code
                )
                if len(letters) == 2:
                    domains[letters[0]] &= NONZERO_DIGITS
                involved = tuple(sorted(set(cells + list(letters))))
                runs.append(Run(tuple(cells), letters, involved))
    adjacency = [[] for _ in domains]
    for run_index, run in enumerate(runs):
        for variable in run.involved:
            adjacency[variable].append(run_index)
    return domains, runs, adjacency


def digits(mask: int):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


def all_different(domains: list[int]):
    fixed = 0
    for domain in domains[:10]:
        if domain.bit_count() == 1:
            if fixed & domain:
                return (), False
            fixed |= domain
    changed = []
    for variable in range(10):
        if domains[variable].bit_count() > 1:
            narrowed = domains[variable] & ~fixed
            if not narrowed:
                return (), False
            if narrowed != domains[variable]:
                domains[variable] = narrowed
                changed.append(variable)
    return changed, True


def process_run(run: Run, domains: list[int]):
    if len(set(run.cells)) != len(run.cells):
        return (), False
    support = {variable: 0 for variable in run.involved}
    for total, assignments in PERMUTATIONS[len(run.cells)].items():
        clue_digits = (total,) if len(run.letters) == 1 else divmod(total, 10)
        if len(clue_digits) != len(run.letters):
            continue
        if any(
            not domains[variable] & (1 << value)
            for variable, value in zip(run.letters, clue_digits)
        ):
            continue
        if (
            len(run.letters) == 2
            and run.letters[0] != run.letters[1]
            and clue_digits[0] == clue_digits[1]
        ):
            continue
        if (
            len(run.letters) == 2
            and run.letters[0] == run.letters[1]
            and clue_digits[0] != clue_digits[1]
        ):
            continue
        for assignment in assignments:
            if any(
                not domains[variable] & (1 << value)
                for variable, value in zip(run.cells, assignment)
            ):
                continue
            for variable, value in zip(run.cells, assignment):
                support[variable] |= 1 << value
            for variable, value in zip(run.letters, clue_digits):
                support[variable] |= 1 << value
    changed = []
    for variable in run.involved:
        narrowed = domains[variable] & support[variable]
        if not narrowed:
            return (), False
        if narrowed != domains[variable]:
            domains[variable] = narrowed
            changed.append(variable)
    return changed, True


def propagate(domains, runs, adjacency) -> bool:
    queue = deque(range(len(runs)))
    queued = [True] * len(runs)
    while True:
        changed, valid = all_different(domains)
        if not valid:
            return False
        for variable in changed:
            for run in adjacency[variable]:
                if not queued[run]:
                    queue.append(run)
                    queued[run] = True
        if not queue:
            return True
        run_index = queue.popleft()
        queued[run_index] = False
        changed, valid = process_run(runs[run_index], domains)
        if not valid:
            return False
        for variable in changed:
            for run in adjacency[variable]:
                if not queued[run]:
                    queue.append(run)
                    queued[run] = True


def solve_domains(domains, runs, adjacency):
    domains = domains.copy()
    if not propagate(domains, runs, adjacency):
        return None
    choices = [
        (domain.bit_count(), variable)
        for variable, domain in enumerate(domains)
        if domain.bit_count() > 1
    ]
    if not choices:
        return domains
    _, variable = min(choices)
    for value in digits(domains[variable]):
        candidate = domains.copy()
        candidate[variable] = 1 << value
        solution = solve_domains(candidate, runs, adjacency)
        if solution is not None:
            return solution
    return None


def solve_puzzle(line: str) -> int:
    domains, runs, adjacency = build_problem(line)
    solution = solve_domains(domains, runs, adjacency)
    if solution is None:
        raise RuntimeError("Kakuro puzzle has no solution")
    result = 0
    for domain in solution[:10]:
        result = result * 10 + next(digits(domain))
    return result


if __name__ == "__main__":
    answers = [solve_puzzle(line) for line in puzzle_lines()]
    assert len(answers) == 200
    assert answers[0] == 8426039571
    assert sum(answers[:10]) == 64414157580
    print(sum(answers))
