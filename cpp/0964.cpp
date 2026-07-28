/*
Project Euler Problem 964: Musical Chairs Revisited
https://projecteuler.net/problem=964

Answer: 4.7126135532e-29

Algorithm adapted from EulerSolve's C++ solution:
https://eulersolve.org/problem/964/
*/

#define EULER_EXPECTED "4.7126135532e-29"
#define main eulersolve_main

#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <string>

#include "cpp_int_compat.hpp"

using boost::multiprecision::cpp_int;

static std::uint64_t choose_u64(int n, int r) {
    if (r < 0 || r > n) return 0;
    r = std::min(r, n - r);
    std::uint64_t x = 1;
    for (int i = 1; i <= r; ++i) {
        x = (x * static_cast<std::uint64_t>(n - r + i)) / static_cast<std::uint64_t>(i);
    }
    return x;
}

static std::uint64_t factorial_u64(int n) {
    std::uint64_t x = 1;
    for (int i = 2; i <= n; ++i) x *= static_cast<std::uint64_t>(i);
    return x;
}

static cpp_int integer_power(cpp_int base, int exponent) {
    cpp_int result = 1;
    while (exponent-- > 0) result *= base;
    return result;
}

static long double big_ratio(const cpp_int& numerator,
                             const cpp_int& denominator) {
    std::string numerator_text = numerator.convert_to<std::string>();
    bool negative = false;
    if (!numerator_text.empty() && numerator_text.front() == '-') {
        negative = true;
        numerator_text.erase(numerator_text.begin());
    }
    const std::string denominator_text = denominator.convert_to<std::string>();
    constexpr std::size_t digits = 16;
    const std::size_t numerator_digits = std::min(digits, numerator_text.size());
    const std::size_t denominator_digits =
        std::min(digits, denominator_text.size());
    const long double numerator_head =
        std::stold(numerator_text.substr(0, numerator_digits));
    const long double denominator_head =
        std::stold(denominator_text.substr(0, denominator_digits));
    const int exponent =
        static_cast<int>(numerator_text.size() - numerator_digits) -
        static_cast<int>(denominator_text.size() - denominator_digits);
    const long double value =
        numerator_head / denominator_head * std::pow(10.0L, exponent);
    return negative ? -value : value;
}

static long double probability(int k) {
    const int n = k * (k - 1) / 2 + 1;
    cpp_int numerator = 0;
    cpp_int denominator = 1;
    for (int r = 0; r < n; ++r) {
        const std::uint64_t dim = choose_u64(n - 1, r);
        cpp_int product = 1;
        for (int i = 1; i <= k; ++i) {
            product *= choose_u64(n - i, r);
        }
        if ((r & 1) != 0) product = -product;
        const cpp_int term_denominator = integer_power(cpp_int(dim), k - 1);
        numerator = numerator * term_denominator + product * denominator;
        denominator *= term_denominator;
    }
    denominator *= factorial_u64(n);
    return big_ratio(numerator, denominator);
}

static bool close_relative(long double a, long double b) {
    return std::abs(a - b) <= std::abs(b) * 1e-12L;
}

int main() {
    assert(close_relative(probability(2), 5e-1L));
    assert(close_relative(probability(3), 1.38888888888888888889e-2L));
    assert(close_relative(probability(4), 6.61375661375661375661e-6L));

    const long double ans = probability(7);
    std::cout << std::scientific << std::setprecision(10) << ans << '\n';
    return 0;
}

#undef main
#include "eulersolve_runner.hpp"
