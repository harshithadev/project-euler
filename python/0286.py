"""
Project Euler Problem 286: Scoring Probabilities
https://projecteuler.net/problem=286

Find q>50 for which exactly 20 successes in 50 shots has probability 0.02.

Answer: 52.6494571953
"""


def exact_score_probability(q: float, target: int = 20) -> float:
    probabilities = [0.0] * (target + 1)
    probabilities[0] = 1.0
    for distance in range(1, 51):
        hit = 1.0 - distance / q
        miss = 1.0 - hit
        following = [0.0] * (target + 1)
        following[0] = probabilities[0] * miss
        for made in range(1, target + 1):
            following[made] = (
                probabilities[made] * miss
                + probabilities[made - 1] * hit
            )
        probabilities = following
    return probabilities[target]


def scoring_parameter(target_probability: float = 0.02) -> float:
    lower, upper = 50.0, 100.0
    for _ in range(80):
        middle = (lower + upper) / 2.0
        if exact_score_probability(middle) < target_probability:
            upper = middle
        else:
            lower = middle
    return (lower + upper) / 2.0


if __name__ == "__main__":
    print(f"{scoring_parameter():.10f}")
