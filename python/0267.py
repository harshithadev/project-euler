"""
Project Euler Problem 267: Billionaire
https://projecteuler.net/problem=267

Choose a fixed betting fraction to maximize the probability of reaching one
billion pounds after 1000 fair coin tosses.

Answer: 0.999992836187
"""
from decimal import Decimal, ROUND_HALF_UP, localcontext
from math import comb, log


def minimum_winning_heads(tosses: int, goal: int) -> int:
    # For h heads, wealth is (1+2f)^h(1-f)^(N-h), maximized at
    # f=(3h-N)/(2N).  The first h whose maximum reaches the goal is the
    # smallest success threshold achievable by any fixed fraction.
    for heads in range((tosses + 2) // 3, tosses + 1):
        fraction = (3 * heads - tosses) / (2 * tosses)
        log_wealth = heads * log(1 + 2 * fraction)
        if heads < tosses:
            log_wealth += (tosses - heads) * log(1 - fraction)
        if log_wealth >= log(goal):
            return heads
    raise ValueError("goal is unreachable")


def billionaire_probability(tosses: int, goal: int, places: int = 12) -> str:
    threshold = minimum_winning_heads(tosses, goal)
    successful = sum(comb(tosses, heads) for heads in range(threshold, tosses + 1))
    with localcontext() as context:
        context.prec = places + 20
        probability = Decimal(successful) / Decimal(2 ** tosses)
        quantum = Decimal(1).scaleb(-places)
        return format(probability.quantize(quantum, rounding=ROUND_HALF_UP), "f")


if __name__ == "__main__":
    print(billionaire_probability(1000, 10 ** 9))
