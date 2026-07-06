"""
Project Euler Problem 79: Passcode Derivation
https://projecteuler.net/problem=79

Given the file of successful three-character login attempts, deduce the
shortest possible secret passcode.

Answer: 73162890
"""
from graphlib import TopologicalSorter
from pathlib import Path

KEYLOG_FILE = Path(__file__).resolve().parent.parent / "data" / "0079_keylog.txt"


def derive_passcode() -> str:
    """Each attempt gives ordering constraints between its digits; a
    topological sort of the precedence graph yields the passcode (each digit
    appears once in this dataset)."""
    graph: dict[str, set[str]] = {}
    for line in KEYLOG_FILE.read_text().split():
        a, b, c = line
        graph.setdefault(a, set())
        graph.setdefault(b, set()).add(a)
        graph.setdefault(c, set()).add(b)
    return "".join(TopologicalSorter(graph).static_order())


if __name__ == "__main__":
    print(derive_passcode())
