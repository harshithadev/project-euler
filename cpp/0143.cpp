/*
Project Euler Problem 143: Torricelli Triangles
https://projecteuler.net/problem=143

Answer: 30758397
*/

#include <algorithm>
#include <cmath>
#include <iostream>
#include <numeric>
#include <unordered_set>
#include <vector>

int main()
{
  constexpr unsigned int Limit = 120000;
  std::vector<std::unordered_set<unsigned int>> neighbours(Limit + 1);

  for (unsigned int m = 2; m <= std::sqrt(Limit) + 1; m++)
    for (unsigned int n = 1; n < m; n++)
    {
      if (std::gcd(m, n) != 1 || (m - n) % 3 == 0)
        continue;
      const auto first = m * m - n * n;
      const auto second = 2 * m * n + n * n;
      for (unsigned int scale = 1; scale * (first + second) <= Limit; scale++)
      {
        const auto left = scale * std::min(first, second);
        const auto right = scale * std::max(first, second);
        neighbours[left].insert(right);
        neighbours[right].insert(left);
      }
    }

  std::unordered_set<unsigned int> totals;
  for (unsigned int p = 1; p <= Limit / 3; p++)
    for (auto q : neighbours[p])
    {
      if (q <= p)
        continue;
      const auto& smaller =
          neighbours[p].size() < neighbours[q].size() ? neighbours[p] : neighbours[q];
      const auto& larger =
          neighbours[p].size() < neighbours[q].size() ? neighbours[q] : neighbours[p];
      for (auto r : smaller)
        if (r > q && p + q + r <= Limit && larger.contains(r))
          totals.insert(p + q + r);
    }

  unsigned long long sum = 0;
  for (auto total : totals)
    sum += total;
  std::cout << sum << '\n';
}
