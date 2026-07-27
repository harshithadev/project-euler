/*
Project Euler Problem 1: Multiples of 3 or 5
https://projecteuler.net/problem=1

Answer: 233168
*/

#include <cstdint>
#include <iostream>

std::int64_t sum_multiples(std::int64_t divisor, std::int64_t limit) {
    const std::int64_t count = (limit - 1) / divisor;
    return divisor * count * (count + 1) / 2;
}

int main() {
    std::cout << sum_multiples(3, 1000) + sum_multiples(5, 1000)
                     - sum_multiples(15, 1000)
              << '\n';
}
