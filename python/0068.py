"""
Project Euler Problem 68: Magic 5-gon Ring
https://projecteuler.net/problem=68

Find the maximum 16-digit string describing a magic 5-gon ring using the
numbers 1 to 10.

Answer: 6531031914842725
"""
from itertools import permutations


def max_magic_5gon() -> str:
    """16 digits forces 10 onto the outer ring. Permute the inner ring and
    derive the outer nodes from the fixed line total; canonical form starts
    at the smallest outer node."""
    best = ""
    numbers = set(range(1, 11))
    for inner in permutations(range(1, 10), 5):
        outer_pool = numbers - set(inner)
        total = None
        lines = []
        ok = True
        for i in range(5):
            a, b = inner[i], inner[(i + 1) % 5]
            if total is None:
                # try every possible external for the first line
                pass
            lines.append((a, b))
        for first_external in outer_pool:
            total = first_external + lines[0][0] + lines[0][1]
            externals = [first_external]
            used = {first_external}
            ok = True
            for a, b in lines[1:]:
                e = total - a - b
                if e not in outer_pool or e in used:
                    ok = False
                    break
                externals.append(e)
                used.add(e)
            if ok:
                # rotate so the smallest external leads
                start = externals.index(min(externals))
                s = ""
                for i in range(5):
                    j = (start + i) % 5
                    s += f"{externals[j]}{lines[j][0]}{lines[j][1]}"
                if len(s) == 16 and s > best:
                    best = s
    return best


if __name__ == "__main__":
    print(max_magic_5gon())
