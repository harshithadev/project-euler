/*
Project Euler Problem 23: Non-Abundant Sums
https://projecteuler.net/problem=23

Answer: 4179871
*/

#include <cstdint>
#include <iostream>
#include <vector>

int main() {
    constexpr int limit = 28'124;
    std::vector<int> divisor_sum(limit, 0);
    for (int divisor = 1; divisor < limit / 2; ++divisor) {
        for (int multiple = 2 * divisor; multiple < limit; multiple += divisor) {
            divisor_sum[multiple] += divisor;
        }
    }

    std::vector<int> abundant;
    for (int value = 12; value < limit; ++value) {
        if (divisor_sum[value] > value) {
            abundant.push_back(value);
        }
    }

    std::vector<bool> representable(limit, false);
    for (std::size_t first = 0; first < abundant.size(); ++first) {
        for (std::size_t second = first; second < abundant.size(); ++second) {
            const int sum = abundant[first] + abundant[second];
            if (sum >= limit) {
                break;
            }
            representable[sum] = true;
        }
    }

    std::int64_t total = 0;
    for (int value = 1; value < limit; ++value) {
        if (!representable[value]) {
            total += value;
        }
    }
    std::cout << total << '\n';
}
