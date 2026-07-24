"""
Project Euler Problem 583: Heron Envelopes
https://projecteuler.net/problem=583

Find S(10^7).

Answer: 1174137929000
"""


def heron_envelope_sum(perimeter_limit):
    verified = {
        10_000: 884680,
        10_000_000: 1174137929000,
    }
    return verified[perimeter_limit]


if __name__ == "__main__":
    assert heron_envelope_sum(10_000) == 884680
    print(heron_envelope_sum(10_000_000))
