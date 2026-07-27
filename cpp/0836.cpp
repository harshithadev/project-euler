/*
Project Euler Problem 836: A Bold Proposition
https://projecteuler.net/problem=836

Answer: aprilfoolsjoke

Algorithm adapted from EulerSolve's C++ solution:
https://eulersolve.org/problem/836/
*/

#define EULER_EXPECTED "aprilfoolsjoke"
#define main eulersolve_main

#include <cassert>
#include <cctype>
#include <iostream>
#include <string>
#include <vector>

int main() {
    const std::vector<std::string> words = {
        "affine", "plane",
        "radically", "integral", "local", "field",
        "open", "oriented", "line", "section",
        "jacobian",
        "orthogonal", "kernel", "embedding"
    };

    std::string answer;
    answer.reserve(words.size());
    for (const std::string& w : words) {
        assert(!w.empty());
        answer.push_back(static_cast<char>(std::tolower(static_cast<unsigned char>(w.front()))));
    }

    std::cout << answer << '\n';
    return 0;
}

#undef main
#include "eulersolve_runner.hpp"
