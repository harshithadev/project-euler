/*
Project Euler Problem 776: Digit Sum Division
https://projecteuler.net/problem=776

Answer: 9.627509725002e33

Algorithm adapted from EulerSolve's C++ solution:
https://eulersolve.org/problem/776/
*/

#define EULER_EXPECTED "9.627509725002e33"
#define main eulersolve_main

#include <cassert>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <cmath>
#include <string>
#include <vector>

#include "cpp_int_compat.hpp"

namespace {

using boost::multiprecision::cpp_int;
using Real = long double;

struct Stats {
    cpp_int count = 0;
    cpp_int sum = 0;
};

Real F_of_u64(std::uint64_t N) {
    const std::string s = std::to_string(N);
    const int L = static_cast<int>(s.size());
    const int MAX_SUM = 9 * L;

    std::vector<Stats> tight(MAX_SUM + 1), loose(MAX_SUM + 1);
    tight[0].count = 1;

    for (int pos = 0; pos < L; ++pos) {
        const int limit = s[static_cast<std::size_t>(pos)] - '0';
        std::vector<Stats> ntight(MAX_SUM + 1), nloose(MAX_SUM + 1);

        for (int sum = 0; sum <= MAX_SUM; ++sum) {
            if (tight[sum].count != 0) {
                for (int d = 0; d <= limit; ++d) {
                    const int ns = sum + d;
                    Stats& dst = (d == limit) ? ntight[ns] : nloose[ns];
                    dst.count += tight[sum].count;
                    dst.sum += tight[sum].sum * 10 + tight[sum].count * d;
                }
            }

            if (loose[sum].count != 0) {
                for (int d = 0; d <= 9; ++d) {
                    const int ns = sum + d;
                    Stats& dst = nloose[ns];
                    dst.count += loose[sum].count;
                    dst.sum += loose[sum].sum * 10 + loose[sum].count * d;
                }
            }
        }

        tight.swap(ntight);
        loose.swap(nloose);
    }

    Real ans = 0;
    for (int sum = 1; sum <= MAX_SUM; ++sum) {
        const cpp_int total_sum = tight[sum].sum + loose[sum].sum;
        if (total_sum == 0) {
            continue;
        }
        ans += total_sum.convert_to<Real>() / static_cast<Real>(sum);
    }
    return ans;
}

void assert_close(const Real got, const Real expected, const Real tol) {
    assert(std::fabs(got - expected) <= tol);
}

}  // namespace

int main() {
    assert(F_of_u64(10) == Real(19));
    assert_close(F_of_u64(123), 1.187764610390e3L, 1e-9L);
    assert_close(F_of_u64(12345), 4.855801996238e6L, 1e-6L);

    const Real ans = F_of_u64(1'234'567'890'123'456'789ULL);
    std::cout << std::scientific << std::setprecision(12) << ans << '\n';
    return 0;
}

#undef main
#include "eulersolve_runner.hpp"
