/*
Project Euler Problem 813: XOR-Powers
https://projecteuler.net/problem=813

Answer: 14063639

Algorithm adapted from EulerSolve's C++ solution:
https://eulersolve.org/problem/813/
*/

#define EULER_EXPECTED "14063639"
#define main eulersolve_main

#include "portable_int128.hpp"

#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using u64 = std::uint64_t;
using u128 = euler_u128;

static constexpr u64 kMod = 1'000'000'007ULL;

static u64 mod_pow(u64 base, u64 exp) {
    u64 res = 1;
    while (exp > 0) {
        if (exp & 1ULL) {
            res = static_cast<u64>((static_cast<u128>(res) * base) % kMod);
        }
        base = static_cast<u64>((static_cast<u128>(base) * base) % kMod);
        exp >>= 1ULL;
    }
    return res;
}

struct BitPolynomial {
    std::vector<u64> words;

    BitPolynomial() = default;
    explicit BitPolynomial(const u64 value) {
        if (value != 0) words.push_back(value);
    }

    void trim() {
        while (!words.empty() && words.back() == 0) words.pop_back();
    }

    bool bit_test(const std::size_t index) const {
        const std::size_t word = index / 64U;
        return word < words.size() && ((words[word] >> (index % 64U)) & 1ULL) != 0;
    }

    std::size_t degree() const {
        assert(!words.empty());
        const u64 high = words.back();
        return (words.size() - 1U) * 64U
               + static_cast<std::size_t>(63 - __builtin_clzll(high));
    }

    friend bool operator==(const BitPolynomial& left, const BitPolynomial& right) {
        return left.words == right.words;
    }
};

static void xor_shifted(BitPolynomial& target,
                        const BitPolynomial& value,
                        const std::size_t shift) {
    const std::size_t word_shift = shift / 64U;
    const unsigned bit_shift = static_cast<unsigned>(shift % 64U);
    const std::size_t needed =
        word_shift + value.words.size() + (bit_shift == 0 ? 0U : 1U);
    if (target.words.size() < needed) target.words.resize(needed, 0);

    for (std::size_t i = 0; i < value.words.size(); ++i) {
        target.words[word_shift + i] ^= value.words[i] << bit_shift;
        if (bit_shift != 0) {
            target.words[word_shift + i + 1U] ^=
                value.words[i] >> (64U - bit_shift);
        }
    }
}

static BitPolynomial clmul(const BitPolynomial& a, const BitPolynomial& b) {
    BitPolynomial result;
    for (std::size_t word_index = 0; word_index < a.words.size(); ++word_index) {
        u64 bits = a.words[word_index];
        while (bits != 0) {
            const unsigned bit = static_cast<unsigned>(__builtin_ctzll(bits));
            xor_shifted(result, b, word_index * 64U + bit);
            bits &= bits - 1ULL;
        }
    }
    result.trim();
    return result;
}

static BitPolynomial clpow(BitPolynomial base, u64 exp) {
    BitPolynomial result(1);
    while (exp > 0) {
        if (exp & 1ULL) {
            result = clmul(result, base);
        }
        exp >>= 1ULL;
        if (exp > 0) {
            base = clmul(base, base);
        }
    }
    return result;
}

static u64 eval_poly_mod(const BitPolynomial& poly_bits, u64 x_mod) {
    const std::size_t deg = poly_bits.degree();
    u64 ans = 0;
    for (std::size_t i = deg + 1; i-- > 0;) {
        ans = static_cast<u64>((static_cast<u128>(ans) * x_mod) % kMod);
        if (poly_bits.bit_test(i)) {
            ++ans;
            if (ans == kMod) {
                ans = 0;
            }
        }
    }
    return ans;
}

int main() {
    const BitPolynomial eleven(11);
    assert(clmul(eleven, eleven) == BitPolynomial(69));
    assert(clpow(eleven, 2) == BitPolynomial(69));

    const u64 three_pow_8 = 6561ULL;
    const u64 two_pow_52 = (1ULL << 52);

    const BitPolynomial f(11);
    const BitPolynomial g = clpow(f, three_pow_8);

    const u64 x = mod_pow(2, two_pow_52);
    std::cout << eval_poly_mod(g, x) << '\n';
    return 0;
}

#undef main
#include "eulersolve_runner.hpp"
