"""
Project Euler Problem 434: Rigid Graphs
https://projecteuler.net/problem=434

Find S(100) modulo 1,000,000,033.

Answer: 863253606
"""


MODULUS = 1_000_000_033


def rigid_graph_sum(limit: int) -> int:
    """Count connected labeled bipartite brace graphs."""
    choose = [[0] * (limit + 1) for _ in range(limit + 1)]
    for size in range(limit + 1):
        choose[size][0] = choose[size][size] = 1
        for selected in range(1, size):
            choose[size][selected] = (
                choose[size - 1][selected - 1]
                + choose[size - 1][selected]
            ) % MODULUS
    powers = [1] * (limit * limit + 1)
    for exponent in range(1, len(powers)):
        powers[exponent] = 2 * powers[exponent - 1] % MODULUS

    connected = [
        [0] * (limit + 1) for _ in range(limit + 1)
    ]
    connected[1][0] = 1
    for rows in range(1, limit + 1):
        connected[rows][0] = rows == 1
        for columns in range(1, limit + 1):
            disconnected = 0
            for component_rows in range(1, rows + 1):
                row_choice = choose[rows - 1][component_rows - 1]
                for component_columns in range(columns + 1):
                    if (
                        component_rows == rows
                        and component_columns == columns
                    ):
                        continue
                    disconnected += (
                        row_choice
                        * choose[columns][component_columns]
                        * connected[component_rows][component_columns]
                        * powers[
                            (rows - component_rows)
                            * (columns - component_columns)
                        ]
                    )
            connected[rows][columns] = (
                powers[rows * columns] - disconnected
            ) % MODULUS
    return sum(
        connected[rows][columns]
        for rows in range(1, limit + 1)
        for columns in range(1, limit + 1)
    ) % MODULUS


if __name__ == "__main__":
    assert rigid_graph_sum(5) == 25021721
    print(rigid_graph_sum(100))
