"""
Project Euler Problem 369: Badugi
https://projecteuler.net/problem=369

Sum f(n) for 4 <= n <= 13.

Answer: 862400558448
"""


def extend_matching(reachable: int, suits: int) -> int:
    result = reachable
    for matched in range(16):
        if not (reachable >> matched) & 1:
            continue
        available = suits & ~matched & 15
        while available:
            suit = available & -available
            result |= 1 << (matched | suit)
            available -= suit
    return result


def matching_automaton():
    start = 1
    states = [start]
    indices = {start: 0}
    for reachable in states:
        for suits in range(16):
            new = extend_matching(reachable, suits)
            if new not in indices:
                indices[new] = len(states)
                states.append(new)
    transitions = [[
        indices[extend_matching(reachable, suits)]
        for suits in range(16)
    ] for reachable in states]
    return states, transitions


def badugi_counts(maximum_cards: int = 13) -> list[int]:
    states, transitions = matching_automaton()
    counts = [[0] * (maximum_cards + 1) for _ in states]
    counts[0][0] = 1
    for _ in range(13):
        next_counts = [
            [0] * (maximum_cards + 1) for _ in states
        ]
        for state, row in enumerate(counts):
            for suits in range(16):
                card_count = suits.bit_count()
                destination = transitions[state][suits]
                for used in range(
                        maximum_cards - card_count + 1):
                    next_counts[destination][
                        used + card_count
                    ] += row[used]
        counts = next_counts

    result = [0] * (maximum_cards + 1)
    complete_matching = 1 << 15
    for state, reachable in enumerate(states):
        if reachable & complete_matching:
            for cards in range(maximum_cards + 1):
                result[cards] += counts[state][cards]
    return result


if __name__ == "__main__":
    values = badugi_counts()
    print(sum(values[4:14]))
