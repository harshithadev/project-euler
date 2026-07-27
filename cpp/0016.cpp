/*
Project Euler Problem 16: Power Digit Sum
https://projecteuler.net/problem=16

Answer: 1366
*/

#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

int main() {
    constexpr std::uint64_t base = 1'000'000'000;
    std::vector<std::uint32_t> blocks{1};
    for (int exponent = 0; exponent < 1000; ++exponent) {
        std::uint64_t carry = 0;
        for (std::uint32_t& block : blocks) {
            const std::uint64_t value = 2ULL * block + carry;
            block = static_cast<std::uint32_t>(value % base);
            carry = value / base;
        }
        if (carry) {
            blocks.push_back(static_cast<std::uint32_t>(carry));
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
