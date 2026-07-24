"""
Project Euler Problem 376: Nontransitive Sets of Dice
https://projecteuler.net/problem=376

Count nontransitive sets of three six-sided dice with pips at most 30.

Answer: 973059630185670
"""


WIN_STATES = 20
WIN_SPACE = WIN_STATES ** 3


def state_transitions():
    transitions = [[] for _ in range(7 ** 3)]
    for used_a in range(7):
        for used_b in range(7):
            for used_c in range(7):
                state = (used_a * 7 + used_b) * 7 + used_c
                for added_a in range(7 - used_a):
                    for added_b in range(7 - used_b):
                        for added_c in range(7 - used_c):
                            new_a = used_a + added_a
                            new_b = used_b + added_b
                            new_c = used_c + added_c
                            base = (
                                (new_a * 7 + new_b) * 7 + new_c
                            ) * WIN_SPACE
                            transitions[state].append((
                                base, new_a, new_b, new_c,
                                added_b * used_a,
                                added_c * used_b,
                                added_a * used_c,
                            ))
    return transitions


TRANSITIONS = state_transitions()


def nontransitive_dice_sets(maximum_pip: int) -> int:
    current = {0: 1}
    for pip in range(1, maximum_pip + 1):
        next_layer: dict[int, int] = {}
        for state, ways in current.items():
            wins_ac = state % 20
            state //= 20
            wins_cb = state % 20
            state //= 20
            wins_ba = state % 20
            face_state = state // 20
            for transition in TRANSITIONS[face_state]:
                base, used_a, used_b, used_c, add_ba, add_cb, add_ac = transition
                new_ba = min(19, wins_ba + add_ba)
                new_cb = min(19, wins_cb + add_cb)
                new_ac = min(19, wins_ac + add_ac)
                if (
                    new_ba + 6 * (6 - used_b) < 19
                    or new_cb + 6 * (6 - used_c) < 19
                    or new_ac + 6 * (6 - used_a) < 19
                ):
                    continue
                if (
                    pip == maximum_pip
                    and (used_a, used_b, used_c) != (6, 6, 6)
                ):
                    continue
                key = base + new_ba * 400 + new_cb * 20 + new_ac
                next_layer[key] = next_layer.get(key, 0) + ways
        current = next_layer
    goal = (
        ((6 * 7 + 6) * 7 + 6) * WIN_SPACE
        + 19 * 400 + 19 * 20 + 19
    )
    return current.get(goal, 0) // 3


if __name__ == "__main__":
    print(nontransitive_dice_sets(30))
