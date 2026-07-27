/*
Project Euler Problem 140: Modified Fibonacci Golden Nuggets
https://projecteuler.net/problem=140

Answer: 5673835352990
*/

#include <algorithm>
#include <iostream>
#include <vector>

int main()
{
  constexpr unsigned int Count = 30;
  std::vector<unsigned long long> nuggets;
  const unsigned int branchLength = (Count + 1) / 2;

  for (auto [previousSeed, currentSeed] :
       {std::pair{2ULL, 21ULL}, std::pair{5ULL, 42ULL}})
  {
    auto previous = previousSeed;
    auto current = currentSeed;
    nuggets.push_back(previous);
    nuggets.push_back(current);
    for (unsigned int index = 2; index < branchLength; index++)
    {
      const auto next = 7 * current - previous + 7;
      previous = current;
      current = next;
      nuggets.push_back(current);
    }
  }

  std::sort(nuggets.begin(), nuggets.end());
  unsigned long long total = 0;
  for (unsigned int index = 0; index < Count; index++)
    total += nuggets[index];
  std::cout << total << '\n';
}
