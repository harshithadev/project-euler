/*
Project Euler Problem 176: Common Cathetus Right-angled Triangles
https://projecteuler.net/problem=176

Answer: 96818198400000
*/

#include <algorithm>
#include <iostream>
#include <limits>
#include <vector>

constexpr unsigned int Primes[] = {
  2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43
};

unsigned long long integerPower(unsigned long long base, unsigned int exponent)
{
  unsigned long long result = 1;
  while (exponent-- > 0)
  {
    if (result > std::numeric_limits<unsigned long long>::max() / base)
      return std::numeric_limits<unsigned long long>::max();
    result *= base;
  }
  return result;
}

unsigned long long multiplySafely(unsigned long long left, unsigned long long right)
{
  if (right != 0 && left > std::numeric_limits<unsigned long long>::max() / right)
    return std::numeric_limits<unsigned long long>::max();
  return left * right;
}

void findMinimum(unsigned int remaining, unsigned int maximumFactor,
                 std::vector<unsigned int>& factors, unsigned long long& best)
{
  if (remaining == 1)
  {
    unsigned long long evenCandidate = 2;
    unsigned long long oddCandidate = 1;
    for (std::size_t index = 0; index < factors.size(); index++)
    {
      const auto exponent = (factors[index] - 1) / 2;
      evenCandidate =
          multiplySafely(evenCandidate, integerPower(Primes[index], exponent));
      oddCandidate =
          multiplySafely(oddCandidate, integerPower(Primes[index + 1], exponent));
    }
    best = std::min(best, std::min(evenCandidate, oddCandidate));
    return;
  }

  for (unsigned int factor = 3;
       factor <= remaining && factor <= maximumFactor; factor += 2)
    if (remaining % factor == 0)
    {
      factors.push_back(factor);
      findMinimum(remaining / factor, factor, factors, best);
      factors.pop_back();
    }
}

int main()
{
  constexpr unsigned int DivisorTarget = 2 * 47547 + 1;
  auto best = std::numeric_limits<unsigned long long>::max();
  std::vector<unsigned int> factors;
  findMinimum(DivisorTarget, DivisorTarget, factors, best);
  std::cout << best << '\n';
}
