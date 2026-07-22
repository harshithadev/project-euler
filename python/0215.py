"""
Project Euler Problem 215: Crack-free Walls
https://projecteuler.net/problem=215

Find W(32, 10).

Answer: 806844323190414
"""


def row_cracks(width: int) -> list[int]:
    rows = []

    def build(position: int, cracks: int) -> None:
        for brick in (2, 3):
            next_position = position + brick
            if next_position == width:
                rows.append(cracks)
            elif next_position < width:
                build(next_position, cracks | (1 << next_position))

    build(0, 0)
    return rows


def crack_free_walls(width: int, height: int) -> int:
    rows = row_cracks(width)
    compatible = [
        [other for other, other_cracks in enumerate(rows) if not cracks & other_cracks]
        for cracks in rows
    ]
    counts = [1] * len(rows)
    for _ in range(height - 1):
        counts = [
            sum(counts[other] for other in compatible[row])
            for row in range(len(rows))
        ]
    return sum(counts)


if __name__ == "__main__":
    print(crack_free_walls(32, 10))
