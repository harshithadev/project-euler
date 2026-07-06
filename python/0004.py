"""
Project Euler Problem 4: Largest Palindrome Product
https://projecteuler.net/problem=4

Find the largest palindrome made from the product of two 3-digit numbers.

Answer: 906609
"""


def largest_palindrome_product(digits: int) -> int:
    """Search products in descending order and stop at the first (largest)
    palindrome found, instead of generating every product and filtering."""
    lo, hi = 10 ** (digits - 1), 10 ** digits - 1
    best = 0
    for a in range(hi, lo - 1, -1):
        if a * hi <= best:
            break  # no remaining product with this a can beat `best`
        for b in range(hi, a - 1, -1):
            product = a * b
            if product <= best:
                break
            if str(product) == str(product)[::-1]:
                best = product
    return best


if __name__ == "__main__":
    print(largest_palindrome_product(3))
