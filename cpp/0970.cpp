/*
Project Euler Problem 970: Kangaroo Hopping over Sixes
https://projecteuler.net/problem=970

Answer: 44754029

Algorithm adapted from EulerSolve's C++ solution:
https://eulersolve.org/problem/970/
*/

#define EULER_EXPECTED "44754029"
#define main eulersolve_main

#include <cmath>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

namespace {

std::string extract_non_six_digits_from_fraction(long double fractional_value,
                                                 int wanted) {
    std::string out;
    out.reserve(static_cast<std::size_t>(wanted));

    long double f = fractional_value;
    if (f < 0.0L) {
        f -= std::floor(f);
    }

    for (int step = 0; static_cast<int>(out.size()) < wanted && step < 100000; ++step) {
        f *= 10.0L;
        int digit = static_cast<int>(std::floor(f + 1e-15L));
        if (digit < 0) {
            digit = 0;
        }
        if (digit > 9) {
            digit = 9;
        }
        f -= static_cast<long double>(digit);
        if (digit != 6) {
            out.push_back(static_cast<char>('0' + digit));
        }
    }

    return out;
}

std::string non_six_digits_large_n(std::int64_t n, int wanted) {
    // Dominant nonzero pole of 1 / (s - 1 + e^{-s}), i.e. 1 + W_1(-1/e).
    constexpr long double alpha =
        -2.0888430156130438559570867167749475005L;
    constexpr long double beta =
        7.4614892856542545569061166121864153345L;
    const long double denominator = alpha * alpha + beta * beta;

    const long double two_pi = 2.0L * std::acos(-1.0L);
    const long double raw = beta * static_cast<long double>(n);
    const long double theta = std::fmod(raw, two_pi);
    const long double cosine = std::cos(theta);
    const long double sine = std::sin(theta);

    const long double envelope =
        2.0L * (cosine * alpha + sine * beta) / denominator;
    const long double sign = envelope >= 0.0L ? 1.0L : -1.0L;

    const long double log10_epsilon =
        alpha * static_cast<long double>(n) / std::log(10.0L) +
        std::log10(std::abs(envelope));

    const long double fractional_exponent =
        -log10_epsilon - std::floor(-log10_epsilon);
    const long double correction =
        sign * std::pow(10.0L, -fractional_exponent);

    const long double base = 2.0L / 3.0L + correction;
    const int q = static_cast<int>(std::floor(base));
    long double r = base - static_cast<long double>(q);
    if (r < 0.0L) {
        r += 1.0L;
    }

    // Last few digits before the shifted position: ...666666 + q.
    std::vector<int> tail(40, 6);
    int carry = q;
    for (int i = static_cast<int>(tail.size()) - 1; i >= 0 && carry != 0; --i) {
        const int value = tail[static_cast<std::size_t>(i)] + carry;
        if (value >= 0) {
            tail[static_cast<std::size_t>(i)] = value % 10;
            carry = value / 10;
        } else {
            const int borrow = (-value + 9) / 10;
            tail[static_cast<std::size_t>(i)] = value + 10 * borrow;
            carry = -borrow;
        }
    }

    std::string out;
    out.reserve(static_cast<std::size_t>(wanted));

    for (int d : tail) {
        if (d != 6) {
            out.push_back(static_cast<char>('0' + d));
            if (static_cast<int>(out.size()) == wanted) {
                return out;
            }
        }
    }

    std::string rest =
        extract_non_six_digits_from_fraction(
            r, wanted - static_cast<int>(out.size()));
    out += rest;
    return out;
}

bool run_checkpoints() {
    const long double e = std::exp(1.0L);
    const long double h2 = e * e - e;
    const long double h3 = e * e * e - 2.0L * e * e + e / 2.0L;

    const std::string d2 =
        extract_non_six_digits_from_fraction(h2 - std::floor(h2), 8);
    const std::string d3 =
        extract_non_six_digits_from_fraction(h3 - std::floor(h3), 8);

    if (d2 != "70774270") {
        std::cerr << "Checkpoint failed for H(2): got " << d2 << '\n';
        return false;
    }
    if (d3 != "55395558") {
        std::cerr << "Checkpoint failed for H(3): got " << d3 << '\n';
        return false;
    }

    return true;
}

}  // namespace

int main() {
    if (!run_checkpoints()) {
        return 1;
    }

    std::cout << non_six_digits_large_n(1'000'000, 8) << '\n';
    return 0;
}

#undef main
#include "eulersolve_runner.hpp"
