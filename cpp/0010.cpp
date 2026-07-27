/*
Project Euler Problem 10: Summation of Primes
https://projecteuler.net/problem=10

Answer: 142913828922
*/

#include <cstdint>
#include <iostream>
#include <vector>

int main() {
    constexpr int limit = 2'000'000;
    std::vector<bool> prime(limit, true);
    prime[0] = prime[1] = false;
    for (int value = 2; value * value < limit; ++value) {
        if (prime[value]) {
            for (int multiple = value * value; multiple < limit; multiple += value) {
                prime[multiple] = false;
            }
        }
    }

    std::int64_t total = 0;
    for (int value = 2; value < limit; ++value) {
        if (prime[value]) {
            total += value;
        }
    }
    std::cout << total << '\n';
}
