/*
Project Euler Problem 20: Factorial Digit Sum
https://projecteuler.net/problem=20

Answer: 648
*/

#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

int main() {
    constexpr std::uint64_t base = 1'000'000'000;
    std::vector<std::uint32_t> blocks{1};
    for (std::uint64_t factor = 2; factor <= 100; ++factor) {
        std::uint64_t carry = 0;
        for (std::uint32_t& block : blocks) {
            const std::uint64_t value = factor * block + carry;
            block = static_cast<std::uint32_t>(value % base);
            carry = value / base;
        }
        while (carry) {
            blocks.push_back(static_cast<std::uint32_t>(carry % base));
            carry /= base;
        }
    }

    int digit_sum = 0;
    for (const std::uint32_t block : blocks) {
        for (const char digit : std::to_string(block)) {
            digit_sum += digit - '0';
        }
    }
    std::cout << digit_sum << '\n';
}
