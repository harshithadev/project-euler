/*
Project Euler Problem 5: Smallest Multiple
https://projecteuler.net/problem=5

Answer: 232792560
*/

#include <iostream>
#include <numeric>

int main() {
    long long result = 1;
    for (long long value = 2; value <= 20; ++value) {
        result = std::lcm(result, value);
    }
    std::cout << result << '\n';
}
