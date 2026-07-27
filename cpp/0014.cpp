/*
Project Euler Problem 14: Longest Collatz Sequence
https://projecteuler.net/problem=14

Answer: 837799
*/

#include <cstdint>
#include <iostream>
#include <vector>

int main() {
    constexpr std::uint64_t limit = 1'000'000;
    std::vector<int> lengths(limit, 0);
    lengths[1] = 1;
    std::uint64_t best_start = 1;
    int best_length = 1;

    for (std::uint64_t start = 2; start < limit; ++start) {
        std::uint64_t value = start;
        std::vector<std::uint64_t> path;
        while (value >= limit || lengths[value] == 0) {
            path.push_back(value);
            value = value % 2 == 0 ? value / 2 : 3 * value + 1;
        }

        int length = lengths[value];
        for (auto iterator = path.rbegin(); iterator != path.rend(); ++iterator) {
            ++length;
            if (*iterator < limit) {
                lengths[*iterator] = length;
            }
        }
        if (lengths[start] > best_length) {
            best_length = lengths[start];
            best_start = start;
        }
    }
    std::cout << best_start << '\n';
}
