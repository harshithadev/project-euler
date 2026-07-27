/*
Project Euler Problem 595: Incremental Random Sort
https://projecteuler.net/problem=595

Answer: 54.17529329

Algorithm adapted from EulerSolve's C++ solution:
https://eulersolve.org/problem/595/
*/

#define EULER_EXPECTED "54.17529329"
#define main eulersolve_main

#include <cstdint>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>

#include "cpp_int_compat.hpp"

using boost::multiprecision::cpp_int;
using Real = long double;

[[maybe_unused]] static cpp_int factorial(int n) {
    cpp_int r = 1;
    for (int i = 2; i <= n; ++i) r *= i;
    return r;
}

int main() {
    constexpr int N = 52;

    std::vector<cpp_int> fact(N + 1);
    fact[0] = 1;
    for (int i = 1; i <= N; ++i) fact[i] = fact[i - 1] * i;

    auto comb = [&](int n, int k) -> cpp_int {
        if (k < 0 || k > n) return 0;
        return fact[n] / (fact[k] * fact[n - k]);
    };

    std::vector<cpp_int> f(N + 1);
    f[0] = 1;
    for (int b = 1; b <= N; ++b) {
        cpp_int fb = 0;
        for (int r = 0; r <= b - 1; ++r) {
            const cpp_int term = comb(b - 1, r) * fact[b - r];
            if (r & 1)
                fb -= term;
            else
                fb += term;
        }
        f[b] = fb;
    }

    std::vector<std::vector<Real>> P(N + 1);
    for (int m = 1; m <= N; ++m) {
        P[m].assign(m + 1, Real(0));
        const Real denom = fact[m].convert_to<Real>();
        for (int b = 1; b <= m; ++b) {
            const cpp_int cnt = comb(m - 1, b - 1) * f[b];
            P[m][b] = cnt.convert_to<Real>() / denom;
        }
    }

    std::vector<Real> E(N + 1);
    E[1] = 0;
    for (int m = 2; m <= N; ++m) {
        Real num = 1;
        for (int b = 1; b < m; ++b) num += P[m][b] * E[b];
        E[m] = num / (Real(1) - P[m][m]);
    }

    auto S = [&](int n) -> Real {
        Real s = 0;
        for (int b = 1; b <= n; ++b) s += P[n][b] * E[b];
        return s;
    };

    {
        const auto s1 = S(1);
        if (s1 != 0) {
            std::cerr << "Validation failed: S(1)\n";
            return 1;
        }
        const auto s2 = S(2);
        if (s2 != 1) {
            std::cerr << "Validation failed: S(2)\n";
            return 1;
        }
        const auto s5 = S(5);
        const Real target = Real(4213) / Real(871);
        if (std::fabs(s5 - target) > 1e-15L) {
            std::cerr << "Validation failed: S(5)\n";
            return 1;
        }
    }

    const auto ans = S(52);
    std::cout << std::fixed << std::setprecision(8) << ans << "\n";
    return 0;
}

#undef main
#include "eulersolve_runner.hpp"
