/*
Project Euler Problem 558: Irrational Base
https://projecteuler.net/problem=558

Answer: 226754889

Algorithm adapted from EulerSolve's C++ solution:
https://eulersolve.org/problem/558/
*/

#define EULER_EXPECTED "226754889"
#define main eulersolve_main

#include "cpp_int_compat.hpp"

#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

namespace {

using u64 = std::uint64_t;
using i64 = std::int64_t;
using Big = boost::multiprecision::cpp_int;

constexpr int kDefaultM = 5000000;
constexpr int kMinE = -180;
constexpr int kMaxE = 90;
constexpr i64 kM = 100000000000000000LL;

struct Options {
    int m = kDefaultM;
    bool run_checkpoints = true;
};

bool parse_nonnegative_int(const std::string& text, int& out) {
    if (text.empty()) return false;
    std::uint64_t value = 0;
    for (char ch : text) {
        if (ch < '0' || ch > '9') return false;
        value = value * 10ULL + static_cast<std::uint64_t>(ch - '0');
        if (value > static_cast<std::uint64_t>(std::numeric_limits<int>::max())) {
            return false;
        }
    }
    out = static_cast<int>(value);
    return true;
}

bool parse_int_after_prefix(const std::string& arg,
                            const std::string& prefix,
                            int& value) {
    if (arg.rfind(prefix, 0U) != 0U) return false;
    return parse_nonnegative_int(arg.substr(prefix.size()), value);
}

bool parse_arguments(int argc, char** argv, Options& options) {
    bool seen_positional_m = false;

    for (int i = 1; i < argc; ++i) {
        std::string arg(argv[i]);

        if (arg == "--skip-checkpoints") {
            options.run_checkpoints = false;
            continue;
        }

        int parsed = 0;
        if (parse_int_after_prefix(arg, "--m=", parsed)) {
            options.m = parsed;
            continue;
        }

        if (!seen_positional_m && parse_nonnegative_int(arg, parsed)) {
            options.m = parsed;
            seen_positional_m = true;
            continue;
        }

        std::cerr << "Unknown argument: " << arg << '\n';
        return false;
    }

    if (options.m <= 0) {
        std::cerr << "m must be positive.\n";
        return false;
    }

    return true;
}

Big power_of_ten(const int exponent) {
    Big value = 1;
    for (int i = 0; i < exponent; ++i) {
        value *= 10;
    }
    return value;
}

Big scaled_real_root(const Big& scale) {
    // r is the positive root of r^3 - r^2 - 1 = 0.  Newton's method is
    // performed entirely with scaled integers, preserving enough decimal
    // places for the lexicographic greedy-representation comparisons below.
    Big x = (scale * 3) / 2;
    const Big scale_cubed = scale * scale * scale;
    for (int iteration = 0; iteration < 40; ++iteration) {
        const Big x_squared = x * x;
        const Big value = x_squared * x - x_squared * scale - scale_cubed;
        const Big derivative = 3 * x_squared - 2 * x * scale;
        const Big delta = value / derivative;
        if (delta == 0) {
            break;
        }
        x -= delta;
    }
    return x;
}

struct RootTable {
    std::vector<i64> u1;
    std::vector<i64> u2;
    std::vector<i64> u3;
};

RootTable build_root_table() {
    RootTable table;
    const int len = kMaxE - kMinE + 1;
    table.u1.resize(static_cast<std::size_t>(len));
    table.u2.resize(static_cast<std::size_t>(len));
    table.u3.resize(static_cast<std::size_t>(len));

    constexpr int kPrecision = 60;
    constexpr int kChunkDigits = 17;
    const Big scale = power_of_ten(kPrecision);
    const Big second_chunk_divisor = power_of_ten(kPrecision - kChunkDigits);
    const Big third_chunk_divisor =
        power_of_ten(kPrecision - 2 * kChunkDigits);
    const Big r = scaled_real_root(scale);

    std::vector<Big> powers(static_cast<std::size_t>(len));
    const int zero_index = -kMinE;
    powers[static_cast<std::size_t>(zero_index)] = scale;
    for (int i = zero_index + 1; i < len; ++i) {
        powers[static_cast<std::size_t>(i)] =
            (powers[static_cast<std::size_t>(i - 1)] * r) / scale;
    }
    for (int i = zero_index - 1; i >= 0; --i) {
        powers[static_cast<std::size_t>(i)] =
            (powers[static_cast<std::size_t>(i + 1)] * scale) / r;
    }

    for (int i = 0; i < len; ++i) {
        const Big& value = powers[static_cast<std::size_t>(i)];
        const i64 y1 = (value / scale).convert_to<i64>();
        table.u1[static_cast<std::size_t>(i)] = y1;

        Big remainder = value % scale;
        const i64 y2 =
            (remainder / second_chunk_divisor).convert_to<i64>();
        table.u2[static_cast<std::size_t>(i)] = y2;

        remainder %= second_chunk_divisor;
        const i64 y3 =
            (remainder / third_chunk_divisor).convert_to<i64>();
        table.u3[static_cast<std::size_t>(i)] = y3;
    }

    return table;
}

inline bool leq_lex(const i64 a1, const i64 a2, const i64 a3,
                    const i64 b1, const i64 b2, const i64 b3) {
    if (a1 != b1) return a1 < b1;
    if (a2 != b2) return a2 < b2;
    return a3 <= b3;
}

struct SolveResult {
    u64 s_m = 0;
    u64 s_10 = 0;
    u64 s_1000 = 0;
};

SolveResult solve_with_table(const int m, const RootTable& table) {
    SolveResult out;

    const int len = static_cast<int>(table.u1.size());
    int i0 = -kMinE;

    for (int j = 1; j <= m; ++j) {
        const i64 n = static_cast<i64>(j) * static_cast<i64>(j);

        if (n == 1) {
            out.s_m += 1;
            if (j == 10) out.s_10 = out.s_m;
            if (j == 1000) out.s_1000 = out.s_m;
            continue;
        }

        while (i0 < len && table.u1[static_cast<std::size_t>(i0)] < n) ++i0;
        if (i0 >= len) {
            throw std::runtime_error("Exponent window exceeded; increase [minE,maxE].");
        }

        int i = i0 - 1;
        i64 rep = 1;

        i64 n1 = n - table.u1[static_cast<std::size_t>(i)] - 1;
        i64 n2 = kM - table.u2[static_cast<std::size_t>(i)] - 1;
        i64 n3 = kM - table.u3[static_cast<std::size_t>(i)];

        while (true) {
            i -= 3;
            while (i >= 0 &&
                   !leq_lex(table.u1[static_cast<std::size_t>(i)],
                            table.u2[static_cast<std::size_t>(i)],
                            table.u3[static_cast<std::size_t>(i)],
                            n1, n2, n3)) {
                --i;
            }
            if (i < 0) {
                throw std::runtime_error("Exponent window underflow; decrease minE.");
            }

            ++rep;

            n1 -= table.u1[static_cast<std::size_t>(i)];
            n2 -= table.u2[static_cast<std::size_t>(i)];
            n3 -= table.u3[static_cast<std::size_t>(i)];

            if (n3 < 0) {
                n3 += kM;
                --n2;
            }
            if (n2 < 0) {
                n2 += kM;
                --n1;
            }

            if (n1 == 0 && n2 == 0 && n3 < 1000) {
                out.s_m += static_cast<u64>(rep);
                break;
            }
        }

        if (j == 10) out.s_10 = out.s_m;
        if (j == 1000) out.s_1000 = out.s_m;
    }

    return out;
}

bool run_validations(const RootTable& table) {
    const SolveResult sample = solve_with_table(1000, table);
    if (sample.s_10 != 61ULL) {
        std::cerr << "Validation failed: S(10) should be 61, got " << sample.s_10 << '\n';
        return false;
    }
    if (sample.s_1000 != 19403ULL) {
        std::cerr << "Validation failed: S(1000) should be 19403, got " << sample.s_1000 << '\n';
        return false;
    }
    return true;
}

}  // namespace

int main(int argc, char** argv) {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    Options options;
    if (!parse_arguments(argc, argv, options)) return 1;

    try {
        const RootTable table = build_root_table();

        if (options.run_checkpoints && !run_validations(table)) {
            return 1;
        }

        const SolveResult result = solve_with_table(options.m, table);
        std::cout << result.s_m << '\n';
    } catch (const std::exception& ex) {
        std::cerr << "Error: " << ex.what() << '\n';
        return 1;
    }

    return 0;
}

#undef main
#include "eulersolve_runner.hpp"
