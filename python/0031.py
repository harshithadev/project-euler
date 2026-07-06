"""
Project Euler Problem 31: Coin Sums
https://projecteuler.net/problem=31

How many different ways can 2 pounds be made using any number of British
coins (1p, 2p, 5p, 10p, 20p, 50p, 100p, 200p)?

Answer: 73682
"""


def coin_ways(target: int, coins: tuple[int, ...]) -> int:
    """Classic unbounded-knapsack counting DP, O(target * len(coins))."""
    ways = [1] + [0] * target
    for coin in coins:
        for amount in range(coin, target + 1):
            ways[amount] += ways[amount - coin]
    return ways[target]


if __name__ == "__main__":
    print(coin_ways(200, (1, 2, 5, 10, 20, 50, 100, 200)))
