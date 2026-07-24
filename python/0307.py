"""
Project Euler Problem 307: Chip Defects
https://projecteuler.net/problem=307

Find the probability that a chip receives at least three of 20,000 defects.

Answer: 0.7311720251
"""
from math import exp, fsum, log1p


def chip_defect_probability(defects: int, chips: int) -> float:
    # Complement: let a chips receive two defects and defects-2a receive one.
    # Start with the all-distinct term and advance a by a stable ratio.
    log_term = sum(log1p(-index / chips) for index in range(defects))
    term = exp(log_term)
    terms = [term]
    doubles = 0
    while defects - 2 * doubles >= 2:
        singles = defects - 2 * doubles
        term *= (
            singles * (singles - 1)
            / (2.0 * (doubles + 1) * (chips - defects + doubles + 1))
        )
        terms.append(term)
        doubles += 1
    return 1.0 - fsum(terms)


if __name__ == "__main__":
    print(f"{chip_defect_probability(20_000, 1_000_000):.10f}")
