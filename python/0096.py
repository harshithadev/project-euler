"""
Project Euler Problem 96: Su Doku
https://projecteuler.net/problem=96

Solve the fifty supplied Sudoku grids and sum the three-digit numbers in the
top-left corners of their solutions.

Answer: 24702
"""
from pathlib import Path

SUDOKU_FILE = Path(__file__).resolve().parent.parent / "data" / "0096_sudoku.txt"
ALL_DIGITS = (1 << 9) - 1


def solve_sudoku(grid: list[list[int]]) -> bool:
    """Backtrack with row/column/box bit masks and choose the remaining cell
    with the fewest candidates at every step (minimum remaining values)."""
    rows = [0] * 9
    columns = [0] * 9
    boxes = [0] * 9
    blanks = []
    for row in range(9):
        for column in range(9):
            digit = grid[row][column]
            if digit:
                bit = 1 << (digit - 1)
                rows[row] |= bit
                columns[column] |= bit
                boxes[(row // 3) * 3 + column // 3] |= bit
            else:
                blanks.append((row, column))

    def search(index: int) -> bool:
        if index == len(blanks):
            return True

        best = index
        best_mask = 0
        best_count = 10
        for candidate_index in range(index, len(blanks)):
            row, column = blanks[candidate_index]
            box = (row // 3) * 3 + column // 3
            mask = ALL_DIGITS & ~(rows[row] | columns[column] | boxes[box])
            count = mask.bit_count()
            if count < best_count:
                best, best_mask, best_count = candidate_index, mask, count
                if count <= 1:
                    break
        if best_count == 0:
            return False

        blanks[index], blanks[best] = blanks[best], blanks[index]
        row, column = blanks[index]
        box = (row // 3) * 3 + column // 3
        mask = best_mask
        while mask:
            bit = mask & -mask
            mask -= bit
            grid[row][column] = bit.bit_length()
            rows[row] |= bit
            columns[column] |= bit
            boxes[box] |= bit
            if search(index + 1):
                return True
            rows[row] ^= bit
            columns[column] ^= bit
            boxes[box] ^= bit
        grid[row][column] = 0
        blanks[index], blanks[best] = blanks[best], blanks[index]
        return False

    return search(0)


def sudoku_corner_sum() -> int:
    lines = SUDOKU_FILE.read_text().splitlines()
    total = 0
    for start in range(0, len(lines), 10):
        grid = [list(map(int, row)) for row in lines[start + 1:start + 10]]
        assert solve_sudoku(grid), lines[start]
        total += 100 * grid[0][0] + 10 * grid[0][1] + grid[0][2]
    return total


if __name__ == "__main__":
    print(sudoku_corner_sum())
