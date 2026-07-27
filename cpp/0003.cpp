/*
Project Euler Problem 3: Largest Prime Factor
https://projecteuler.net/problem=3

Answer: 6857
*/

#include <cstdint>
#include <iostream>

std::int64_t largest_prime_factor(std::int64_t value) {
    std::int64_t largest = 1;
    for (std::int64_t factor = 2; factor * factor <= value; ++factor) {
        while (value % factor == 0) {
            largest = factor;
            value /= factor;
        }
    }
    return value > 1 ? value : largest;
}

int main() {
    std::cout << largest_prime_factor(600'851'475'143LL) << '\n';
}
