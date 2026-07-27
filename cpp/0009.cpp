/*
Project Euler Problem 9: Special Pythagorean Triplet
https://projecteuler.net/problem=9

Answer: 31875000
*/

#include <iostream>

int main() {
    for (int a = 1; a < 1000 / 3; ++a) {
        for (int b = a + 1; b < (1000 - a) / 2; ++b) {
            const int c = 1000 - a - b;
            if (a * a + b * b == c * c) {
                std::cout << a * b * c << '\n';
                return 0;
            }
        }
    }
    return 1;
}
