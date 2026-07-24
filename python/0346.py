"""
Project Euler Problem 346: Strong Repunits
https://projecteuler.net/problem=346

Sum all strong repunits below 10^12.

Answer: 336108797689259276
"""


def strong_repunits(limit: int) -> set[int]:
    values = {1}
    base = 2
    while base * base + base + 1 < limit:
        power = base * base
        repunit = 1 + base + power
        while repunit < limit:
            values.add(repunit)
            power *= base
            repunit += power
        base += 1
    return values


if __name__ == "__main__":
    print(sum(strong_repunits(10 ** 12)))
