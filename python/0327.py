"""
Project Euler Problem 327: Rooms of Doom
https://projecteuler.net/problem=327

Find the sum of M(C, 30) for 3 <= C <= 40.

Answer: 34315549139516
"""


def minimum_cards(capacity: int, rooms: int) -> int:
    shifted_requirement = 1
    for _ in range(1, rooms):
        shuttle_capacity = capacity - 2
        trips = (
            shifted_requirement + shuttle_capacity - 1
        ) // shuttle_capacity
        shifted_requirement += 2 * trips - 1
    return shifted_requirement + 1


def card_sum(rooms: int, maximum_capacity: int) -> int:
    return sum(
        minimum_cards(capacity, rooms)
        for capacity in range(3, maximum_capacity + 1)
    )


if __name__ == "__main__":
    print(card_sum(30, 40))
