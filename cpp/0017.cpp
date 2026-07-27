/*
Project Euler Problem 17: Number Letter Counts
https://projecteuler.net/problem=17

Answer: 21124
*/

#include <array>
#include <iostream>
#include <string>

std::string spell(int value) {
    static const std::array<std::string, 20> ones = {
        "", "one", "two", "three", "four", "five", "six", "seven", "eight",
        "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen",
        "sixteen", "seventeen", "eighteen", "nineteen",
    };
    static const std::array<std::string, 10> tens = {
        "", "", "twenty", "thirty", "forty", "fifty",
        "sixty", "seventy", "eighty", "ninety",
    };
    if (value == 1000) {
        return "onethousand";
    }

    std::string result;
    if (value >= 100) {
        result += ones[value / 100] + "hundred";
        value %= 100;
        if (value) {
            result += "and";
        }
    }
    if (value >= 20) {
        result += tens[value / 10];
        value %= 10;
    }
    if (value) {
        result += ones[value];
    }
    return result;
}

int main() {
    std::size_t total = 0;
    for (int value = 1; value <= 1000; ++value) {
        total += spell(value).size();
    }
    std::cout << total << '\n';
}
