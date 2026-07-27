/*
Project Euler Problem 21: Amicable Numbers
https://projecteuler.net/problem=21

Answer: 31626
*/

#include <iostream>
#include <vector>

int main() {
    constexpr int limit = 10'000;
    std::vector<int> divisor_sum(limit, 0);
    for (int divisor = 1; divisor < limit / 2; ++divisor) {
        for (int multiple = 2 * divisor; multiple < limit; multiple += divisor) {
            divisor_sum[multiple] += divisor;
        }
    }

    int total = 0;
    for (int value = 2; value < limit; ++value) {
        const int partner = divisor_sum[value];
        if (partner != value && partner < limit && divisor_sum[partner] == value) {
            total += value;
        }
    }
    std::cout << total << '\n';
}
