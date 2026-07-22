"""
Project Euler Problem 126: Cuboid Layers
https://projecteuler.net/problem=126

Find the least layer size that occurs for exactly one thousand distinct
cuboids/layer numbers.

Answer: 18522
"""


def layer_size(a: int, b: int, c: int, layer: int) -> int:
    offset = layer - 1
    return 2 * (a * b + a * c + b * c) + 4 * offset * (a + b + c) + 4 * offset * (offset - 1)


def first_layer_frequency(target: int) -> int:
    """Enumerate ordered cuboid dimensions and successive layers under a
    bound, doubling the bound until the least requested frequency is found."""
    limit = 256
    while True:
        counts = [0] * (limit + 1)
        a = 1
        while layer_size(a, a, a, 1) <= limit:
            b = a
            while layer_size(a, b, b, 1) <= limit:
                c = b
                while layer_size(a, b, c, 1) <= limit:
                    layer = 1
                    cubes = layer_size(a, b, c, layer)
                    while cubes <= limit:
                        counts[cubes] += 1
                        layer += 1
                        cubes = layer_size(a, b, c, layer)
                    c += 1
                b += 1
            a += 1
        for cubes, count in enumerate(counts):
            if count == target:
                return cubes
        limit *= 2


if __name__ == "__main__":
    print(first_layer_frequency(1000))
