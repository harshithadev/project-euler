/*
Project Euler Problem 195: Inscribed Circles of Triangles with One Angle of 60 Degrees
https://projecteuler.net/problem=195

Answer: 75085391
*/

#include <cmath>
#include <iostream>
#include <numeric>

unsigned long long integerSquareRoot(unsigned long long value)
{
  auto root = static_cast<unsigned long long>(std::sqrt(static_cast<double>(value)));
  while ((root + 1) * (root + 1) <= value)
    root++;
  while (root * root > value)
    root--;
  return root;
}

int main()
{
  constexpr unsigned long long MaxRadius = 1053779;
  const auto maxProduct = integerSquareRoot(12 * MaxRadius * MaxRadius);
  unsigned long long total = 0;

  for (unsigned long long m = 2; m <= maxProduct; m++)
    for (unsigned long long n = 1;
         n < m && n <= maxProduct / m; n++)
    {
      if (std::gcd(m, n) != 1)
        continue;
      const auto a = m * (m + 2 * n);
      const auto b = n * (n + 2 * m);
      const auto c = m * m + m * n + n * n;
      const auto common = std::gcd(std::gcd(a, b), c);
      const auto scaledBound = 2 * MaxRadius * common;
      const auto numerator = integerSquareRoot(3 * scaledBound * scaledBound);
      total += numerator / (3 * m * n);
    }

  std::cout << total << '\n';
}
