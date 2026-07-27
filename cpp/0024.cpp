/*
Project Euler Problem 24: Lexicographic Permutations
https://projecteuler.net/problem=24

Answer: 2783915460
*/

#include <array>
#include <iostream>
#include <string>

int main() {
    constexpr std::array<int, 11> factorial = {
        1, 1, 2, 6, 24, 120, 720, 5'040, 40'320, 362'880, 3'628'800,
    };
    std::string available = "0123456789";
    std::string result;
    int rank = 1'000'000 - 1;

    for (int remaining = 10; remaining > 0; --remaining) {
        const int block = factorial[remaining - 1];
        const int index = rank / block;
        rank %= block;
        result += available[index];
        available.erase(static_cast<std::size_t>(index), 1);
    }
    std::cout << result << '\n';
}
