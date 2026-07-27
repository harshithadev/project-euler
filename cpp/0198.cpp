/*
Project Euler Problem 198: Ambiguous Numbers
https://projecteuler.net/problem=198

Answer: 52374425
*/

#include <cmath>
#include <cstdint>
#include <iostream>
#include <utility>
#include <vector>

int main()
{
  constexpr std::uint64_t MaxDenominator = 100000000;
  constexpr std::uint64_t ReciprocalBound = 100;
  constexpr auto ProductLimit = MaxDenominator / 2;
  std::uint64_t total = ProductLimit - ReciprocalBound / 2;

  const auto maximumStart =
      static_cast<std::uint64_t>(std::sqrt(static_cast<double>(ProductLimit)));
  std::vector<std::pair<std::uint64_t, std::uint64_t>> stack;
  for (std::uint64_t start = ReciprocalBound; start <= maximumStart; start++)
  {
    stack.clear();
    stack.emplace_back(start, start + 1);
    while (!stack.empty())
    {
      const auto [left, right] = stack.back();
      stack.pop_back();
      if (left * right > ProductLimit)
        continue;
      total++;
      const auto middle = left + right;
      stack.emplace_back(left, middle);
      stack.emplace_back(middle, right);
    }
  }

  std::cout << total << '\n';
}
