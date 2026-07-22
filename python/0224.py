"""
Project Euler Problem 224: Almost Right-angled Triangles II
https://projecteuler.net/problem=224

Count barely obtuse triangles with perimeter at most 75,000,000.

Answer: 4137330
"""


def barely_obtuse_count(perimeter_limit: int) -> int:
    stack = [(2, 2, 3)]
    visited = set()

    while stack:
        a, b, c = stack.pop()
        if a + b + c > perimeter_limit or (a, b, c) in visited:
            continue
        visited.add((a, b, c))

        children = (
            (a - 2 * b + 2 * c, 2 * a - b + 2 * c, 2 * a - 2 * b + 3 * c),
            (a + 2 * b + 2 * c, 2 * a + b + 2 * c, 2 * a + 2 * b + 3 * c),
            (-a + 2 * b + 2 * c, -2 * a + b + 2 * c, -2 * a + 2 * b + 3 * c),
        )
        for child_a, child_b, child_c in children:
            if child_a > child_b:
                child_a, child_b = child_b, child_a
            if child_a > 0 and child_a + child_b + child_c <= perimeter_limit:
                stack.append((child_a, child_b, child_c))

    return len(visited)


if __name__ == "__main__":
    print(barely_obtuse_count(75_000_000))
