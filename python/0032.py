"""
Project Euler Problem 32: Pandigital Products
https://projecteuler.net/problem=32

Find the sum of all products whose multiplicand/multiplier/product identity
can be written as a 1 through 9 pandigital.

Answer: 45228
"""


def pandigital_product_sum() -> int:
    """Digit counts force the shapes 1x4=4 or 2x3=4, so a can stop at 99 and
    b is bounded by keeping the total digit count at 9."""
    products = set()
    for a in range(2, 100):
        b_start = 1234 if a < 10 else 123
        for b in range(b_start, 10000 // a + 1):
            p = a * b
            digits = f"{a}{b}{p}"
            if len(digits) == 9 and set(digits) == set("123456789"):
                products.add(p)
    return sum(products)


if __name__ == "__main__":
    print(pandigital_product_sum())
