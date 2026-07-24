"""
Project Euler Problem 359: Hilbert's New Hotel
https://projecteuler.net/problem=359

Sum P(f,r) over f*r=71328803586048, modulo 10^8.

Answer: 40632119
"""


MODULUS = 100_000_000


def occupant(floor: int, room: int,
             modulus: int | None = MODULUS) -> int:
    result = (floor + 1) // 2 * floor
    if floor > 1 and floor % 2:
        result -= (floor + 1) // 2

    even_increment = 2 * floor + 1 if floor % 2 == 0 else 1
    odd_increment = 2 * floor if floor % 2 else 2
    if floor == 1:
        even_increment, odd_increment = 2, 3

    even_rooms = room // 2
    odd_rooms = (room - 1) // 2
    result += (
        even_rooms * (even_increment - 2)
        + even_rooms * (even_rooms + 1)
    )
    result += (
        odd_rooms * (odd_increment - 2)
        + odd_rooms * (odd_rooms + 1)
    )
    return result if modulus is None else result % modulus


def hotel_sum() -> int:
    number = 2 ** 27 * 3 ** 12
    total = 0
    power_two = 1
    for _ in range(28):
        power_three = 1
        for _ in range(13):
            floor = power_two * power_three
            total += occupant(floor, number // floor)
            total %= MODULUS
            power_three *= 3
        power_two *= 2
    return total


if __name__ == "__main__":
    print(hotel_sum())
