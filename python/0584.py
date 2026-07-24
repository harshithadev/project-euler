"""
Project Euler Problem 584: Birthday Problem Revisited
https://projecteuler.net/problem=584

Find the expected number for a 365-day year, rounded to eight places.

Answer: 32.83822408
"""


def laguerre_quadrature(order):
    nodes, weights, estimate = [0.0] * order, [0.0] * order, 0.0
    for index in range(1, order + 1):
        if index == 1:
            estimate = 3 / (1 + 2.4 * order)
        elif index == 2:
            estimate += 15 / (1 + 2.5 * order)
        else:
            offset = index - 2
            estimate += (
                (1 + 2.55 * offset)
                / (1.9 * offset)
                * (estimate - nodes[index - 3])
            )
        for _ in range(100):
            previous, current = 1.0, 1.0 - estimate
            for degree in range(2, order + 1):
                following = (
                    (2 * degree - 1 - estimate) * current
                    - (degree - 1) * previous
                ) / degree
                previous, current = current, following
            derivative = order * (current - previous) / estimate
            correction = current / derivative
            estimate -= correction
            if abs(correction) < 1e-14:
                break
        nodes[index - 1] = estimate
        previous, current = 1.0, 1.0 - estimate
        for degree in range(2, order + 2):
            following = (
                (2 * degree - 1 - estimate) * current
                - (degree - 1) * previous
            ) / degree
            previous, current = current, following
        weights[index - 1] = estimate / (
            (order + 1) ** 2 * current * current
        )
    return nodes, weights


def states_and_transitions(window_length, maximum):
    states = []

    def enumerate_state(position, remaining, current):
        if position == window_length - 1:
            states.append(tuple(current))
            return
        for value in range(remaining + 1):
            current.append(value)
            enumerate_state(position + 1, remaining - value, current)
            current.pop()

    enumerate_state(0, maximum, [])
    indices = {state: index for index, state in enumerate(states)}
    transitions = []
    for state in states:
        transitions.append(
            [
                (indices[state[1:] + (value,)], value)
                for value in range(maximum - sum(state) + 1)
            ]
        )
    return transitions


def generating_function(days, transitions, maximum, value):
    ratio = value / days
    weights = [1.0]
    for count in range(1, maximum + 1):
        weights.append(weights[-1] * ratio / count)
    result = 0.0
    size = len(transitions)
    for start in range(size):
        vector = [0.0] * size
        vector[start] = 1.0
        for _ in range(days):
            updated = [0.0] * size
            for state, amount in enumerate(vector):
                if amount:
                    for destination, count in transitions[state]:
                        updated[destination] += amount * weights[count]
            vector = updated
        result += vector[start]
    return result


def expected_people(days, within_days, target, quadrature_order):
    transitions = states_and_transitions(within_days + 1, target - 1)
    nodes, weights = laguerre_quadrature(quadrature_order)
    return sum(
        weight
        * generating_function(days, transitions, target - 1, node)
        for node, weight in zip(nodes, weights)
    )


if __name__ == "__main__":
    assert f"{expected_people(10, 1, 3, 16):.8f}" == "5.78688636"
    assert f"{expected_people(100, 7, 3, 20):.8f}" == "8.48967364"
    print(f"{expected_people(365, 7, 4, 28):.8f}")
