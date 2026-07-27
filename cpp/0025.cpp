/*
Project Euler Problem 25: 1000-digit Fibonacci Number
https://projecteuler.net/problem=25

Answer: 4782
*/

#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

using BigInteger = std::vector<std::uint32_t>;
constexpr std::uint64_t kBase = 1'000'000'000;

BigInteger add(const BigInteger& first, const BigInteger& second) {
    BigInteger result(std::max(first.size(), second.size()), 0);
    std::uint64_t carry = 0;
    for (std::size_t index = 0; index < result.size(); ++index) {
        std::uint64_t value = carry;
        if (index < first.size()) {
            value += first[index];
        }
        if (index < second.size()) {
            value += second[index];
        }
        result[index] = static_cast<std::uint32_t>(value % kBase);
        carry = value / kBase;
    }
    if (carry) {
        result.push_back(static_cast<std::uint32_t>(carry));
    }
    return result;
}

std::size_t digit_count(const BigInteger& value) {
    return (value.size() - 1) * 9 + std::to_string(value.back()).size();
}

int main() {
    BigInteger previous{1};
    BigInteger current{1};
    int index = 2;
    while (digit_count(current) < 1000) {
        BigInteger next = add(previous, current);
        previous = std::move(current);
        current = std::move(next);
        ++index;
    }
    std::cout << index << '\n';
}
