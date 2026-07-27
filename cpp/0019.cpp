/*
Project Euler Problem 19: Counting Sundays
https://projecteuler.net/problem=19

Answer: 171
*/

#include <array>
#include <iostream>

bool leap_year(int year) {
    return year % 400 == 0 || (year % 4 == 0 && year % 100 != 0);
}

int main() {
    constexpr std::array<int, 12> month_lengths =
        {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
    int first_weekday = 1;  // Monday, 1 January 1900; Sunday is zero.
    int sundays = 0;

    for (int year = 1900; year <= 2000; ++year) {
        for (int month = 0; month < 12; ++month) {
            if (year >= 1901 && first_weekday == 0) {
                ++sundays;
            }
            int days = month_lengths[month];
            if (month == 1 && leap_year(year)) {
                ++days;
            }
            first_weekday = (first_weekday + days) % 7;
        }
    }
    std::cout << sundays << '\n';
}
