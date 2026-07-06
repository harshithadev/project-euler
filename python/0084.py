"""
Project Euler Problem 84: Monopoly Odds
https://projecteuler.net/problem=84

With two 4-sided dice, find the three most-visited Monopoly squares as a
six-digit modal string.

Answer: 101524
"""

# board indices
GO, JAIL, G2J = 0, 10, 30
CC = {2, 17, 33}
CH = {7, 22, 36}
C1, E3, H2, R1 = 11, 24, 39, 5
NEXT_R = {7: 15, 22: 25, 36: 5}
NEXT_U = {7: 12, 22: 28, 36: 12}


def monopoly_modal(dice_sides: int) -> str:
    """Exact Markov chain on (square, consecutive-doubles) states; card
    effects are folded in as transition probabilities, then the stationary
    distribution is found by power iteration."""
    def landing_distribution(square: int) -> dict[int, float]:
        """Where you end up (and with what probability) after landing on
        `square` and resolving cards/G2J."""
        if square == G2J:
            return {JAIL: 1.0}
        if square in CC:
            out = {square: 14 / 16, GO: 1 / 16, JAIL: 1 / 16}
            return out
        if square in CH:
            out = {square: 6 / 16}
            for dest in (GO, JAIL, C1, E3, H2, R1, NEXT_R[square], NEXT_U[square]):
                out[dest] = out.get(dest, 0) + 1 / 16
            out[NEXT_R[square]] += 1 / 16  # 'next railway' appears twice
            back3 = (square - 3) % 40
            # back 3 squares may itself land on CC (33 from 36)
            if back3 in CC:
                out[back3] = out.get(back3, 0) + (14 / 16) / 16
                out[GO] = out.get(GO, 0) + (1 / 16) / 16
                out[JAIL] = out.get(JAIL, 0) + (1 / 16) / 16
            else:
                out[back3] = out.get(back3, 0) + 1 / 16
            return out
        return {square: 1.0}

    # states: (square, doubles_count 0..2)
    probs = {(GO, 0): 1.0}
    rolls = [
        (d1, d2)
        for d1 in range(1, dice_sides + 1)
        for d2 in range(1, dice_sides + 1)
    ]
    p_roll = 1 / len(rolls)

    for _ in range(200):  # power iteration to convergence
        new: dict[tuple[int, int], float] = {}
        for (square, doubles), p in probs.items():
            for d1, d2 in rolls:
                if d1 == d2 and doubles == 2:
                    # third consecutive double: straight to jail
                    key = (JAIL, 0)
                    new[key] = new.get(key, 0) + p * p_roll
                    continue
                target = (square + d1 + d2) % 40
                for dest, q in landing_distribution(target).items():
                    # doubles streak continues only on a double; jail resets it
                    nd = doubles + 1 if d1 == d2 and dest != JAIL else 0
                    new_key = (dest, nd)
                    new[new_key] = new.get(new_key, 0) + p * p_roll * q
        probs = new

    by_square = [0.0] * 40
    for (square, _), p in probs.items():
        by_square[square] += p
    top3 = sorted(range(40), key=lambda s: -by_square[s])[:3]
    return "".join(f"{s:02d}" for s in top3)


if __name__ == "__main__":
    print(monopoly_modal(4))
