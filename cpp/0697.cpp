/*
Project Euler Problem 697: Randomly Decaying Sequence
https://projecteuler.net/problem=697

Answer: 4343871.06

Algorithm adapted from EulerSolve's C++ solution:
https://eulersolve.org/problem/697/
*/

#define EULER_EXPECTED "4343871.06"
#define main eulersolve_main

#include <cassert>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>

namespace {

long double regularized_gamma_q(const long double a, const long double x) {
    if (a <= 0.0L || x < 0.0L) {
        return std::numeric_limits<long double>::quiet_NaN();
    }
    if (x == 0.0L) {
        return 1.0L;
    }

    constexpr long double kEpsilon = 1e-19L;
    const long double log_prefactor =
        -x + a * std::log(x) - std::lgamma(a);

    if (x < a + 1.0L) {
        long double ap = a;
        long double term = 1.0L / a;
        long double sum = term;
        for (int iteration = 1; iteration <= 100'000; ++iteration) {
            ap += 1.0L;
            term *= x / ap;
            sum += term;
            if (std::fabs(term) <= std::fabs(sum) * kEpsilon) {
                break;
            }
        }
        const long double p = sum * std::exp(log_prefactor);
        return std::max(0.0L, std::min(1.0L, 1.0L - p));
    }

    const long double tiny =
        std::numeric_limits<long double>::min() / kEpsilon;
    long double b = x + 1.0L - a;
    long double c = 1.0L / tiny;
    long double d = 1.0L / b;
    long double fraction = d;
    for (int iteration = 1; iteration <= 100'000; ++iteration) {
        const long double an =
            -static_cast<long double>(iteration)
            * (static_cast<long double>(iteration) - a);
        b += 2.0L;
        d = an * d + b;
        if (std::fabs(d) < tiny) d = tiny;
        c = b + an / c;
        if (std::fabs(c) < tiny) c = tiny;
        d = 1.0L / d;
        const long double delta = d * c;
        fraction *= delta;
        if (std::fabs(delta - 1.0L) <= kEpsilon) {
            break;
        }
    }
    return std::max(
        0.0L, std::min(1.0L, std::exp(log_prefactor) * fraction));
}

long double gamma_p_inv_75(const long double a) {
    constexpr long double kTargetQ = 0.25L;
    long double low = 0.0L;
    long double high = a + 10.0L * std::sqrt(a) + 10.0L;
    while (regularized_gamma_q(a, high) > kTargetQ) {
        high *= 2.0L;
    }
    for (int iteration = 0; iteration < 100; ++iteration) {
        const long double middle = (low + high) / 2.0L;
        if (regularized_gamma_q(a, middle) > kTargetQ) {
            low = middle;
        } else {
            high = middle;
        }
    }
    return (low + high) / 2.0L;
}

long double log10_c_for_n(const long double n) {
    const long double ln_c = gamma_p_inv_75(n);
    return ln_c / std::log(10.0L);
}

}  // namespace

int main() {
    const long double ln_c_100 = gamma_p_inv_75(100.0L);
    const long double log10_c_100 = ln_c_100 / std::log(10.0L);
    assert(std::fabs(log10_c_100 - 46.27L) < 0.01L);
    assert(std::fabs(regularized_gamma_q(100.0L, ln_c_100) - 0.25L) < 1e-12L);

    const long double n = 10'000'000.0L;
    const long double ln_c = gamma_p_inv_75(n);
    assert(std::fabs(regularized_gamma_q(n, ln_c) - 0.25L) < 1e-10L);

    const long double answer = log10_c_for_n(n);
    std::cout << std::fixed << std::setprecision(2) << static_cast<double>(answer) << '\n';
    return 0;
}

#undef main
#include "eulersolve_runner.hpp"
