"""
Project Euler Problem 194: Coloured Configurations
https://projecteuler.net/problem=194

Find the last eight digits of N(25,75,1984).

Answer: 61190912
"""
from math import comb


A_DIFFERENCES = (0, 4, 54, 198, 264, 120)
B_DIFFERENCES = (0, 6, 76, 240, 288, 120)


def unit_extensions(colours: int, differences: tuple[int, ...]) -> int:
    """Evaluate the degree-five chromatic polynomial by forward differences."""
    offset = colours - 2
    return sum(value * comb(offset, order) for order, value in enumerate(differences))


def configuration_count(
    type_a: int,
    type_b: int,
    colours: int,
    modulus: int | None = None,
) -> int:
    extensions_a = unit_extensions(colours, A_DIFFERENCES)
    extensions_b = unit_extensions(colours, B_DIFFERENCES)
    if modulus is None:
        return (
            comb(type_a + type_b, type_a)
            * colours * (colours - 1)
            * extensions_a ** type_a
            * extensions_b ** type_b
        )
    return (
        comb(type_a + type_b, type_a)
        * colours * (colours - 1)
        * pow(extensions_a, type_a, modulus)
        * pow(extensions_b, type_b, modulus)
    ) % modulus


if __name__ == "__main__":
    print(configuration_count(25, 75, 1984, 10 ** 8))
