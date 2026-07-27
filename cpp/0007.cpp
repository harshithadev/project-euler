/*
Project Euler Problem 7: 10 001st Prime
https://projecteuler.net/problem=7

Answer: 104743
*/

#include <iostream>
#include <vector>

int main() {
    constexpr int limit = 200'000;
    std::vector<bool> prime(limit, true);
    prime[0] = prime[1] = false;
    for (int value = 2; value * value < limit; ++value) {
        if (prime[value]) {
            for (int multiple = value * value; multiple < limit; multiple += value) {
                prime[multiple] = false;
            }
        }
    }

    int count = 0;
    for (int value = 2; value < limit; ++value) {
        if (prime[value] && ++count == 10'001) {
            std::cout << value << '\n';
            return 0;
        }
    }
    return 1;
}
