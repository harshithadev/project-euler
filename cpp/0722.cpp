/*
Project Euler Problem 722: Slowly Converging Series
https://projecteuler.net/problem=722

Answer: 3.376792776502e132

Algorithm adapted from EulerSolve's C++ solution:
https://eulersolve.org/problem/722/
*/

#define EULER_EXPECTED "3.376792776502e132"
#define main eulersolve_main

#include <cassert>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>

namespace {

using Dec = long double;

std::string format_sci_12(const Dec& x) {
    assert(x > 0);

    const Dec ten = 10;
    long long exp10 = static_cast<long long>(std::floor(std::log10(x)));
    Dec mant = x / pow(ten, exp10);

    const Dec scale = pow(ten, 12);
    mant = std::floor(mant * scale + Dec(0.5L)) / scale;
    if (mant >= ten) {
        mant /= ten;
        ++exp10;
    }

    std::ostringstream oss;
    oss << std::fixed << std::setprecision(12) << mant;
    oss << 'e' << exp10;
    return oss.str();
}

Dec E1_direct_m4() {
    const Dec q = Dec(1) - Dec(1) / 16;
    Dec sum = 0;

    for (int d = 1;; ++d) {
        const Dec qd = pow(q, d);
        const Dec term = Dec(d) * qd / (Dec(1) - qd);
        sum += term;
        if (term < 1e-40L) {
            break;
        }
    }
    return sum;
}

Dec bernoulli_even(const int n) {
    if (n == 4 || n == 8) {
        return Dec(-1) / 30;
    }
    if (n == 16) {
        return Dec(-3617) / 510;
    }
    assert(false);
    return 0;
}

Dec E_odd_modular(const int k, const int p) {
    assert(k >= 3 && (k & 1) == 1);

    const int m = (k + 1) / 2;
    const int weight = 2 * m;

    const Dec q = Dec(1) - pow(Dec(2), -p);
    const Dec t = -log(q);
    const Dec y = t / (Dec(2) * std::acos(-1.0L));

    const Dec B = bernoulli_even(weight);
    const Dec y_neg_pow = pow(y, -weight);

    // G = (1 - E_{2m}(iy)) * B_{2m} / (4m), and E_{2m}(iy) ~ y^{-2m}
    return (Dec(1) - y_neg_pow) * B / (Dec(4) * m);
}

}  // namespace

int main() {
    assert(format_sci_12(E1_direct_m4()) == "3.872155809243e2");
    assert(format_sci_12(E_odd_modular(3, 8)) == "2.767385314772e10");
    assert(format_sci_12(E_odd_modular(7, 15)) == "6.725803486744e39");

    std::cout << format_sci_12(E_odd_modular(15, 25)) << '\n';
    return 0;
}

#undef main
#include "eulersolve_runner.hpp"
