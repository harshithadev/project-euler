/*
Project Euler Problem 779: Prime Factor and Exponent
https://projecteuler.net/problem=779

Answer: 0.547326103833

Algorithm adapted from EulerSolve's C++ solution:
https://eulersolve.org/problem/779/
*/

#define EULER_EXPECTED "0.547326103833"
#define main eulersolve_main

#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <vector>

static std::vector<int> sieve_primes(int n) {
    std::vector<bool> is_prime(n + 1, true);
    is_prime[0] = false;
    if (n >= 1) {
        is_prime[1] = false;
    }
    for (int i = 2; 1LL * i * i <= n; ++i) {
        if (!is_prime[i]) {
            continue;
        }
        for (int j = i * i; j <= n; j += i) {
            is_prime[j] = false;
        }
    }
    std::vector<int> primes;
    for (int i = 2; i <= n; ++i) {
        if (is_prime[i]) {
            primes.push_back(i);
        }
    }
    return primes;
}

static long double brute_f1_average(int n) {
    std::vector<int> spf(n + 1, 0);
    for (int i = 2; i <= n; ++i) {
        if (spf[i] != 0) {
            continue;
        }
        spf[i] = i;
        if (1LL * i * i > n) {
            continue;
        }
        for (int j = i * i; j <= n; j += i) {
            if (spf[j] == 0) {
                spf[j] = i;
            }
        }
    }
    long double sum = 0.0L;
    for (int x = 2; x <= n; ++x) {
        int p = spf[x];
        int t = x;
        int a = 0;
        while (t % p == 0) {
            t /= p;
            ++a;
        }
        sum += static_cast<long double>(a - 1) / static_cast<long double>(p);
    }
    return sum / static_cast<long double>(n - 1);
}

int main() {
    using Real = long double;

    const int max_prime = 2'000'000;
    const auto primes = sieve_primes(max_prime);

    Real prefix = 1;
    Real f1 = 0;
    Real total = 0;

    for (int p_int : primes) {
        const Real p = Real(p_int);
        const Real pm1 = p - 1;

        f1 += prefix / (p * p * pm1);
        total += prefix / (p * pm1 * pm1);
        prefix *= pm1 / p;
    }

    const Real tail_bound = Real(1) / (Real(2) * Real(max_prime) * Real(max_prime));
    assert(tail_bound < 5e-13L);

    const Real stated_f1 = 0.282419756159L;
    assert(std::fabs(f1 - stated_f1) < 1e-9L);

    const long double brute = brute_f1_average(200000);
    const long double theo = f1;
    assert(std::fabs(brute - theo) < 2e-4L);

    std::cout << std::fixed << std::setprecision(12) << total << '\n';
    return 0;
}

#undef main
#include "eulersolve_runner.hpp"
