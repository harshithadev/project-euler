/*
Project Euler Problem 4: Largest Palindrome Product
https://projecteuler.net/problem=4

Answer: 906609
*/

#include <algorithm>
#include <iostream>
#include <string>

bool is_palindrome(int value) {
    const std::string text = std::to_string(value);
    return std::equal(text.begin(), text.end(), text.rbegin());
}

int main() {
    int best = 0;
    for (int first = 999; first >= 100; --first) {
        if (first * 999 <= best) {
            break;
        }
        for (int second = first; second <= 999; ++second) {
            const int product = first * second;
            if (product > best && is_palindrome(product)) {
                best = product;
            }
        }
    }
    std::cout << best << '\n';
}
