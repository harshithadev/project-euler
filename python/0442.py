"""
Project Euler Problem 442: Eleven-free Integers
https://projecteuler.net/problem=442

Find E(10^18).

Answer: 1295552661530920149
"""

from collections import deque
from functools import lru_cache


def automaton(maximum_digits: int):
    patterns = []
    power = 11
    while len(str(power)) <= maximum_digits:
        patterns.append(str(power))
        power *= 11
    children = [{}]
    failure = [0]
    forbidden = [False]
    for pattern in patterns:
        state = 0
        for character in pattern:
            digit = int(character)
            if digit not in children[state]:
                children[state][digit] = len(children)
                children.append({})
                failure.append(0)
                forbidden.append(False)
            state = children[state][digit]
        forbidden[state] = True
    queue = deque(children[0].values())
    while queue:
        state = queue.popleft()
        for digit, next_state in children[state].items():
            queue.append(next_state)
            fallback = failure[state]
            while fallback and digit not in children[fallback]:
                fallback = failure[fallback]
            failure[next_state] = children[fallback].get(digit, 0)
            forbidden[next_state] |= forbidden[failure[next_state]]
    transitions = [[0] * 10 for _ in children]
    for state in range(len(children)):
        for digit in range(10):
            fallback = state
            while fallback and digit not in children[fallback]:
                fallback = failure[fallback]
            transitions[state][digit] = children[fallback].get(digit, 0)
    return transitions, forbidden


def count_free(maximum: int, transitions, forbidden) -> int:
    digits = tuple(map(int, str(maximum)))

    @lru_cache(maxsize=None)
    def count(position, state, started, tight):
        if position == len(digits):
            return int(started)
        maximum_digit = digits[position] if tight else 9
        result = 0
        for digit in range(maximum_digit + 1):
            next_tight = tight and digit == maximum_digit
            if not started and digit == 0:
                result += count(
                    position + 1, 0, False, next_tight
                )
            else:
                next_state = transitions[state][digit]
                if not forbidden[next_state]:
                    result += count(
                        position + 1,
                        next_state,
                        True,
                        next_tight,
                    )
        return result

    return count(0, 0, False, True)


def eleven_free(index: int) -> int:
    high = index
    transitions, forbidden = automaton(len(str(high)))
    while count_free(high, transitions, forbidden) < index:
        high *= 2
        transitions, forbidden = automaton(len(str(high)))
    low = 1
    while low < high:
        middle = (low + high) // 2
        if count_free(middle, transitions, forbidden) < index:
            low = middle + 1
        else:
            high = middle
    return low


if __name__ == "__main__":
    assert eleven_free(3) == 3
    assert eleven_free(200) == 213
    assert eleven_free(500_000) == 531563
    print(eleven_free(10**18))
