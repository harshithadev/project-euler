/*
Project Euler Problem 6: Sum Square Difference
https://projecteuler.net/problem=6

Answer: 25164150
*/

#include <iostream>

int main() {
    constexpr long long n = 100;
    constexpr long long sum = n * (n + 1) / 2;
    constexpr long long square_sum = n * (n + 1) * (2 * n + 1) / 6;
    std::cout << sum * sum - square_sum << '\n';
}
