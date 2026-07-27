/*
Project Euler Problem 12: Highly Divisible Triangular Number
https://projecteuler.net/problem=12

Answer: 76576500
*/

#include <iostream>

int divisor_count(long long value) {
    int count = 1;
    for (long long factor = 2; factor * factor <= value; ++factor) {
        int exponent = 0;
        while (value % factor == 0) {
            value /= factor;
            ++exponent;
        }
        count *= exponent + 1;
    }
    return value > 1 ? count * 2 : count;
}

int main() {
    for (long long index = 1;; ++index) {
        const int divisors = index % 2 == 0
            ? divisor_count(index / 2) * divisor_count(index + 1)
            : divisor_count(index) * divisor_count((index + 1) / 2);
        if (divisors > 500) {
            std::cout << index * (index + 1) / 2 << '\n';
            return 0;
        }
    }
}
