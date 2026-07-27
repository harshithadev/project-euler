/*
Project Euler Problem 15: Lattice Paths
https://projecteuler.net/problem=15

Answer: 137846528820
*/

#include <cstdint>
#include <iostream>

int main() {
    std::uint64_t paths = 1;
    for (std::uint64_t value = 1; value <= 20; ++value) {
        paths = paths * (20 + value) / value;
    }
    std::cout << paths << '\n';
}
