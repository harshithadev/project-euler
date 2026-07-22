"""
Project Euler Problem 107: Minimal Network
https://projecteuler.net/problem=107

Find the maximum weight saving obtained by reducing the supplied connected
network to a minimum spanning tree.

Answer: 259679
"""
from pathlib import Path

NETWORK_FILE = Path(__file__).resolve().parent.parent / "data" / "0107_network.txt"


def maximum_network_saving() -> int:
    """Parse each undirected edge once, then use Kruskal's algorithm with a
    path-compressed disjoint-set structure to construct the MST."""
    matrix = [line.split(",") for line in NETWORK_FILE.read_text().splitlines()]
    edges = []
    for row in range(len(matrix)):
        for column in range(row + 1, len(matrix)):
            if matrix[row][column] != "-":
                edges.append((int(matrix[row][column]), row, column))

    parent = list(range(len(matrix)))
    ranks = [0] * len(matrix)

    def find(vertex: int) -> int:
        while parent[vertex] != vertex:
            parent[vertex] = parent[parent[vertex]]
            vertex = parent[vertex]
        return vertex

    def union(left: int, right: int) -> bool:
        left_root, right_root = find(left), find(right)
        if left_root == right_root:
            return False
        if ranks[left_root] < ranks[right_root]:
            left_root, right_root = right_root, left_root
        parent[right_root] = left_root
        if ranks[left_root] == ranks[right_root]:
            ranks[left_root] += 1
        return True

    tree_weight = sum(weight for weight, left, right in sorted(edges) if union(left, right))
    return sum(weight for weight, _, _ in edges) - tree_weight


if __name__ == "__main__":
    print(maximum_network_saving())
