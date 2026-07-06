"""
Project Euler Problem 39: Integer Right Triangles
https://projecteuler.net/problem=39

For which perimeter p <= 1000 is the number of right triangles with
integral sides maximised?

Answer: 840
"""


def most_solutions_perimeter(limit: int) -> int:
    """For each perimeter p and leg a, b is determined:
    b = p(p - 2a) / (2(p - a)); count integer solutions."""
    counts = [0] * (limit + 1)
    for p in range(12, limit + 1, 2):  # perimeter of a Pythagorean triple is even
        for a in range(1, p // 3):
            num = p * (p - 2 * a)
            den = 2 * (p - a)
            if num % den == 0 and a <= num // den:
                counts[p] += 1
    return max(range(limit + 1), key=lambda p: counts[p])


if __name__ == "__main__":
    print(most_solutions_perimeter(1000))
