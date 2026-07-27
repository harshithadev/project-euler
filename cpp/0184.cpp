/*
Project Euler Problem 184: Triangles Containing the Origin
https://projecteuler.net/problem=184

Answer: 1725323624056
*/

#include <algorithm>
#include <iostream>
#include <map>
#include <numeric>
#include <utility>
#include <vector>

unsigned long long choose2(unsigned long long value)
{
  return value < 2 ? 0 : value * (value - 1) / 2;
}

unsigned long long choose3(unsigned long long value)
{
  return value < 3 ? 0 : value * (value - 1) * (value - 2) / 6;
}

int main()
{
  constexpr int Radius = 105;
  std::map<std::pair<int, int>, unsigned int> rayCounts;
  for (int x = -Radius + 1; x < Radius; x++)
    for (int y = -Radius + 1; y < Radius; y++)
      if ((x != 0 || y != 0) && x * x + y * y < Radius * Radius)
      {
        const auto common = std::gcd(std::abs(x), std::abs(y));
        rayCounts[{x / common, y / common}]++;
      }

  std::vector<std::pair<int, int>> directions;
  for (const auto& [direction, count] : rayCounts)
  {
    static_cast<void>(count);
    directions.push_back(direction);
  }
  std::sort(directions.begin(), directions.end(), [](const auto& left, const auto& right)
  {
    const auto leftHalf = left.second > 0 || (left.second == 0 && left.first >= 0);
    const auto rightHalf = right.second > 0 || (right.second == 0 && right.first >= 0);
    if (leftHalf != rightHalf)
      return leftHalf > rightHalf;
    return static_cast<long long>(left.first) * right.second
           > static_cast<long long>(left.second) * right.first;
  });

  std::vector<unsigned long long> weights;
  unsigned long long pointCount = 0;
  for (const auto& direction : directions)
  {
    weights.push_back(rayCounts[direction]);
    pointCount += weights.back();
  }

  const auto half = directions.size() / 2;
  std::vector<unsigned long long> prefix(2 * weights.size() + 1, 0);
  for (std::size_t index = 0; index < 2 * weights.size(); index++)
    prefix[index + 1] = prefix[index] + weights[index % weights.size()];

  unsigned long long openSemicircle = 0;
  for (std::size_t index = 0; index < weights.size(); index++)
  {
    const auto weight = weights[index];
    const auto interior = prefix[index + half] - prefix[index + 1];
    openSemicircle += weight * choose2(interior)
                      + choose2(weight) * interior + choose3(weight);
  }

  unsigned long long antipodal = 0;
  for (std::size_t index = 0; index < half; index++)
  {
    const auto first = weights[index];
    const auto opposite = weights[index + half];
    antipodal += first * opposite * (pointCount - first - opposite)
                 + choose2(first) * opposite + first * choose2(opposite);
  }

  std::cout << choose3(pointCount) - openSemicircle - antipodal << '\n';
}
