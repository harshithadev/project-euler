"""
Project Euler Problem 83: Path Sum: Four Ways
https://projecteuler.net/problem=83

Find the minimal path sum from top-left to bottom-right moving in all four
directions.

Answer: 425185
"""
import heapq
from pathlib import Path

MATRIX_FILE = Path(__file__).resolve().parent.parent / "data" / "0083_matrix.txt"


def minimal_path_sum() -> int:
    """Dijkstra over the grid graph (non-negative weights), O(n^2 log n)."""
    matrix = [
        [int(x) for x in line.split(",")]
        for line in MATRIX_FILE.read_text().strip().splitlines()
    ]
    n = len(matrix)
    dist = [[None] * n for _ in range(n)]
    heap = [(matrix[0][0], 0, 0)]
    while heap:
        d, r, c = heapq.heappop(heap)
        if dist[r][c] is not None:
            continue
        dist[r][c] = d
        if r == n - 1 and c == n - 1:
            return d
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < n and 0 <= nc < n and dist[nr][nc] is None:
                heapq.heappush(heap, (d + matrix[nr][nc], nr, nc))
    raise RuntimeError("unreachable")


if __name__ == "__main__":
    print(minimal_path_sum())
