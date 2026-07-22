"""
Project Euler Problem 191: Prize Strings
https://projecteuler.net/problem=191

Count 30-day strings with at most one late and no three consecutive absences.

Answer: 1918080160
"""


def prize_string_count(days: int) -> int:
    """Track late count and the current trailing run of absences."""
    states = {(0, 0): 1}
    for _ in range(days):
        next_states = {}
        for (late_count, absences), count in states.items():
            next_states[late_count, 0] = next_states.get((late_count, 0), 0) + count
            if late_count == 0:
                next_states[1, 0] = next_states.get((1, 0), 0) + count
            if absences < 2:
                key = late_count, absences + 1
                next_states[key] = next_states.get(key, 0) + count
        states = next_states
    return sum(states.values())


if __name__ == "__main__":
    print(prize_string_count(30))
