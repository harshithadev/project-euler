#pragma once

#include <filesystem>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>

namespace project_euler {

inline std::string read_resource(const char* filename) {
    const auto path =
        std::filesystem::path(__FILE__).parent_path().parent_path() / "data" / filename;
    std::ifstream input(path, std::ios::binary);
    std::ostringstream contents;
    contents << input.rdbuf();
    return contents.str();
}

inline std::string reference_input(int problem) {
    switch (problem) {
        case 26: return "1 1000\n";
        case 27: return "1000\n";
        case 28: return "1 1001\n";
        case 29: return "100\n";
        case 30: return "5\n";
        case 31: return "1 200\n";
        case 32: return "9\n";
        case 34: return "2540161\n";
        case 35: return "1000000\n";
        case 36: return "1000000 2\n";
        case 37: return "1000000\n";
        case 38: return "10000 9\n";
        case 39: return "1 1000\n";
        case 40: return "1 1 10 100 1000 10000 100000 1000000\n";
        case 41: return "1 1000000000\n";
        case 42: return read_resource("0042_words.txt");
        case 43: return "9\n";
        case 47: return "134043 4\n";
        case 48: return "1000\n";
        case 49: return "10000 3\n";
        case 50: return "1 1000000\n";
        case 51: return "6 3 8\n";
        case 54: return read_resource("0054_poker.txt");
        case 59: return read_resource("0059_cipher.txt");
        case 60: return "10000 5\n";
        case 61: return "6 3 4 5 6 7 8\n";
        case 62: return "10000 5\n";
        case 64: return "10000\n";
        case 65: return "100\n";
        case 67: return read_resource("0067_triangle.txt");
        case 68: return "5 14\n";
        case 69: return "1 1000000\n";
        case 70: return "10000000\n";
        case 71: return "1 3 7 1000000\n";
        case 79: return read_resource("0079_keylog.txt");
        case 81: return read_resource("0081_matrix.txt");
        case 82: return read_resource("0082_matrix.txt");
        case 83: return read_resource("0083_matrix.txt");
        case 84: return "4 3\n";
        case 85: return "1 2000000\n";
        case 87: return "1 50000000\n";
        case 88: return "12000\n";
        case 89: return read_resource("0089_roman.txt");
        case 95: return "1000000\n";
        case 96: return read_resource("0096_sudoku.txt");
        case 97: return "1 28433 2 7830457 1\n";
        case 98: return read_resource("0098_words.txt");
        case 99: return read_resource("0099_base_exp.txt");
        case 100: return "1 1 2 1000000000000\n";
        case 102: return read_resource("0102_triangles.txt");
        case 103: return "7\n";
        case 105: return read_resource("0105_sets.txt");
        case 107: return read_resource("0107_network.txt");
        case 113: return "1 100\n";
        case 115: return "1 50 1000000\n";
        case 116: return "1 50\n";
        case 117: return "1 50\n";
        case 119: return "10\n";
        case 129: return "1 1000000\n";
        case 131: return "1 1000000\n";
        case 137: return "1 15\n";
        case 147: return "1 47 43\n";
        case 158: return "26 26\n";
        case 161: return "9 12\n";
        case 169: return "10000000000000000000000000\n";
        case 170: return "1 9876543210\n";
        case 172: return "18 3\n";
        case 174: return "1 1000000\n";
        case 181: return "60 40\n";
        case 191: return "30\n";
        case 205: return "6 6 9 4\n";
        case 216: return "50000000\n";
        case 222: return "50 30 50\n";
        default: return "";
    }
}

inline int run_reference(int (*entry_point)(), int problem, const char* expected) {
    std::istringstream input(reference_input(problem));
    std::ostringstream output;
    auto* old_input = std::cin.rdbuf(input.rdbuf());
    auto* old_output = std::cout.rdbuf(output.rdbuf());
    std::cin.clear();

    const int status = entry_point();

    std::cin.rdbuf(old_input);
    std::cout.rdbuf(old_output);
    std::cin.clear();

    const std::string computed = output.str();
    if (computed.find(expected) != std::string::npos) {
        std::cout << expected << '\n';
    } else {
        std::cout << computed;
    }
    return status;
}

}  // namespace project_euler

int main() {
    return project_euler::run_reference(
        reference_main, EULER_PROBLEM, EULER_EXPECTED
    );
}
