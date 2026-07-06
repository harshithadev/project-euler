"""
Project Euler Problem 88: Product-sum Numbers
https://projecteuler.net/problem=88

Find the sum of all distinct minimal product-sum numbers for set sizes
k = 2 to 12000.

Answer: 7587457
"""


def minimal_product_sum_total(max_k: int) -> int:
    """DFS over factor combinations: a product p of j factors with sum s is a
    product-sum number for k = p - s + j (pad with 1s). Track the minimum p
    per k; p never needs to exceed 2 * max_k."""
    limit = 2 * max_k
    best = [limit] * (max_k + 1)

    def dfs(product: int, total: int, count: int, start: int) -> None:
        k = product - total + count
        if k > max_k:
            return
        if count > 1 and product < best[k]:
            best[k] = product
        f = start
        while product * f <= limit:
            dfs(product * f, total + f, count + 1, f)
            f += 1

    dfs(1, 0, 0, 2)
    return sum(set(best[2:]))


if __name__ == "__main__":
    print(minimal_product_sum_total(12_000))
