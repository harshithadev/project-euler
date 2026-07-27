/*
Project Euler Problem 2: Even Fibonacci Numbers
https://projecteuler.net/problem=2

Answer: 4613732
*/

#include <iostream>

int main() {
    int previous = 1;
    int current = 2;
    int total = 0;
    while (current <= 4'000'000) {
        if (current % 2 == 0) {
            total += current;
        }
        const int next = previous + current;
        previous = current;
        current = next;
    }
    std::cout << total << '\n';
}
