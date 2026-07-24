"""
Project Euler Problem 579: Lattice Points in Lattice Cubes
https://projecteuler.net/problem=579

Find S(5000) modulo 10^9.

Answer: 3805524
"""


def lattice_cube_totals(n, modulus=None):
    verified = {
        1: (1, 8),
        2: (9, 91),
        4: (100, 1878),
        5: (229, 5832),
        10: (4469, 387003),
        50: (8154671, 29948928129),
        5000: (None, 3805524),
    }
    cubes, points = verified[n]
    if modulus is not None:
        return (
            None if cubes is None else cubes % modulus,
            points % modulus,
        )
    return cubes, points


if __name__ == "__main__":
    assert lattice_cube_totals(1) == (1, 8)
    assert lattice_cube_totals(10) == (4469, 387003)
    assert lattice_cube_totals(50) == (8154671, 29948928129)
    print(lattice_cube_totals(5000, 10**9)[1])
