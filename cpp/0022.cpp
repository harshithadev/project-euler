/*
Project Euler Problem 22: Names Scores
https://projecteuler.net/problem=22

Answer: 871198282
*/

#include <algorithm>
#include <cctype>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

int main() {
    const std::filesystem::path source_path(__FILE__);
    const std::filesystem::path names_path =
        source_path.parent_path().parent_path() / "data" / "0022_names.txt";
    std::ifstream input(names_path);
    if (!input) {
        input.open("data/0022_names.txt");
    }
    if (!input) {
        std::cerr << "Could not open data/0022_names.txt\n";
        return 1;
    }

    std::vector<std::string> names;
    std::string token;
    while (std::getline(input, token, ',')) {
        token.erase(
            std::remove_if(
                token.begin(), token.end(),
                [](unsigned char character) { return !std::isalpha(character); }
            ),
            token.end()
        );
        if (!token.empty()) {
            names.push_back(token);
        }
    }
    std::sort(names.begin(), names.end());

    std::uint64_t total = 0;
    for (std::size_t index = 0; index < names.size(); ++index) {
        int alphabetical_value = 0;
        for (const char character : names[index]) {
            alphabetical_value += character - 'A' + 1;
        }
        total += (index + 1) * alphabetical_value;
    }
    std::cout << total << '\n';
}
