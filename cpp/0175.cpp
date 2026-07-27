/*
Project Euler Problem 175: Fractions and Sum of Powers of Two
https://projecteuler.net/problem=175

Answer: 1,13717420,8
*/

#include <algorithm>
#include <iostream>
#include <numeric>
#include <utility>
#include <vector>

int main()
{
  unsigned int numerator = 123456789;
  unsigned int denominator = 987654321;
  const auto common = std::gcd(numerator, denominator);
  numerator /= common;
  denominator /= common;

  std::vector<std::pair<unsigned int, unsigned int>> runs;
  while (numerator != denominator)
  {
    if (numerator > denominator)
    {
      const auto length = (numerator - 1) / denominator;
      numerator -= length * denominator;
      runs.emplace_back(0, length);
    }
    else
    {
      const auto length = (denominator - 1) / numerator;
      denominator -= length * numerator;
      runs.emplace_back(1, length);
    }
  }
  std::reverse(runs.begin(), runs.end());
  if (runs.front().first == 1)
    runs.front().second++;
  else
    runs.insert(runs.begin(), {1, 1});

  for (std::size_t index = 0; index < runs.size(); index++)
  {
    if (index > 0)
      std::cout << ',';
    std::cout << runs[index].second;
  }
  std::cout << '\n';
}
