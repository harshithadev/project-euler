/*
Project Euler Problem 751: Concatenation Coincidence
https://projecteuler.net/problem=751

Answer: 2.223561019313554106173177

Algorithm adapted from EulerSolve's C++ solution:
https://eulersolve.org/problem/751/
*/

#define EULER_EXPECTED "2.223561019313554106173177"
#define main eulersolve_main

#include "cpp_int_compat.hpp"

#include <cassert>
#include <iostream>
#include <string>
#include <vector>

namespace {

using BigInt = boost::multiprecision::cpp_int;

BigInt power_of_ten(const int exponent) {
    BigInt value = 1;
    for (int i = 0; i < exponent; ++i) value *= 10;
    return value;
}

class Dec {
public:
    Dec() = default;
    Dec(const int value) : raw_(BigInt(value) * scale()) {}
    explicit Dec(const char* text) { parse(text); }
    explicit Dec(const std::string& text) { parse(text); }

    int floor_int() const {
        return (raw_ / scale()).convert_to<int>();
    }

    const BigInt& raw() const { return raw_; }

    static const BigInt& scale() {
        static const BigInt value = power_of_ten(kPrecision);
        return value;
    }

    friend Dec operator+(const Dec& left, const Dec& right) {
        return from_raw(left.raw_ + right.raw_);
    }

    friend Dec operator-(const Dec& left, const Dec& right) {
        return from_raw(left.raw_ - right.raw_);
    }

    friend Dec operator*(const Dec& left, const Dec& right) {
        return from_raw((left.raw_ * right.raw_) / scale());
    }

private:
    static constexpr int kPrecision = 100;
    BigInt raw_ = 0;

    static Dec from_raw(const BigInt& raw) {
        Dec value;
        value.raw_ = raw;
        return value;
    }

    void parse(const std::string& text) {
        const std::size_t dot = text.find('.');
        const std::string whole =
            dot == std::string::npos ? text : text.substr(0, dot);
        std::string fraction =
            dot == std::string::npos ? std::string() : text.substr(dot + 1);
        if (fraction.size() > static_cast<std::size_t>(kPrecision)) {
            fraction.resize(kPrecision);
        } else {
            fraction.append(
                static_cast<std::size_t>(kPrecision) - fraction.size(), '0');
        }

        raw_ = BigInt(whole) * scale();
        if (!fraction.empty()) raw_ += BigInt(fraction);
    }
};

std::vector<int> sequence_terms(Dec theta, const int count) {
    std::vector<int> terms;
    terms.reserve(static_cast<std::size_t>(count));

    Dec b = theta;
    for (int i = 0; i < count; ++i) {
        const int a = b.floor_int();
        terms.push_back(a);
        b = Dec(a) * (b - Dec(a) + Dec(1));
    }

    return terms;
}

Dec tau_from_theta(const Dec& theta, const int frac_digits) {
    Dec b = theta;
    const int a1 = b.floor_int();

    std::string repr = std::to_string(a1);
    repr.push_back('.');

    std::string frac;
    frac.reserve(static_cast<std::size_t>(frac_digits + 32));

    while (static_cast<int>(frac.size()) < frac_digits) {
        const int a = b.floor_int();
        b = Dec(a) * (b - Dec(a) + Dec(1));
        const int next_a = b.floor_int();
        frac += std::to_string(next_a);
    }

    frac.resize(static_cast<std::size_t>(frac_digits));
    repr += frac;
    return Dec(repr);
}

Dec fixed_point_theta() {
    Dec theta("2.2");
    for (int i = 0; i < 30; ++i) {
        theta = tau_from_theta(theta, 80);
    }
    return theta;
}

std::string rounded_24(const Dec& value) {
    constexpr int kDigits = 24;
    const BigInt divisor = power_of_ten(100 - kDigits);
    const BigInt units = (value.raw() + divisor / 2) / divisor;
    std::string digits = units.to_string();
    if (digits.size() <= static_cast<std::size_t>(kDigits)) {
        digits.insert(
            digits.begin(),
            static_cast<std::size_t>(kDigits + 1) - digits.size(),
            '0');
    }
    digits.insert(digits.end() - kDigits, '.');
    return digits;
}

}  // namespace

int main() {
    {
        const Dec sample_theta("2.956938891377988");
        const std::vector<int> sample_terms = sequence_terms(sample_theta, 10);
        const std::vector<int> fibonacci = {2, 3, 5, 8, 13, 21, 34, 55, 89, 144};
        assert(sample_terms == fibonacci);
    }

    const std::string answer = rounded_24(fixed_point_theta());
    assert(answer == "2.223561019313554106173177");
    std::cout << answer << '\n';
    return 0;
}

#undef main
#include "eulersolve_runner.hpp"
