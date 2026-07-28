/*
Project Euler Problem 959: Asymmetric Random Walk
https://projecteuler.net/problem=959

Answer: 0.857162085

Algorithm adapted from EulerSolve's C++ solution:
https://eulersolve.org/problem/959/
*/

#define EULER_EXPECTED "0.857162085"
#define main eulersolve_main

#include <cassert>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <string>
#include <utility>

#include "cpp_int_compat.hpp"

namespace {

using boost::multiprecision::cpp_int;

long double f_value(int a, int b) {
    if (a == b) {
        return 0.0L;
    }

    const int ab = a + b;
    constexpr int precision = 80;
    const cpp_int scale(std::string("1") + std::string(precision, '0'));
    const cpp_int cutoff(std::string("1") +
                         std::string(precision - 70, '0'));
    cpp_int term = scale;
    cpp_int sum = scale;

    for (int t = 0; t < 100000; ++t) {
        cpp_int next = term;
        for (int i = 1; i <= ab; ++i) {
            next *= ab * t + i;
        }
        for (int i = 1; i <= a; ++i) {
            next /= a * t + i;
        }
        for (int i = 1; i <= b; ++i) {
            next /= b * t + i;
        }
        for (int i = 0; i < ab; ++i) {
            next /= 2;
        }

        term = std::move(next);
        sum += term;
        if (term < cutoff) {
            break;
        }
    }

    return scale.convert_to<long double>() / sum.convert_to<long double>();
}

void run_validations() {
    const long double v11 = f_value(1, 1);
    assert(v11 == 0.0L);

    const long double v12 = f_value(1, 2);
    const long double target = 0.427050983124842272L;
    assert(std::abs(v12 - target) < 1e-15L);
}

}  // namespace

int main() {
    run_validations();
    const long double ans = f_value(89, 97);
    std::cout << std::fixed << std::setprecision(9) << ans << '\n';
    return 0;
}

#undef main
#include "eulersolve_runner.hpp"
