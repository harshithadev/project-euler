/*
Project Euler Problem 177: Integer Angled Quadrilaterals
https://projecteuler.net/problem=177

Answer: 129325
*/

#include <algorithm>
#include <array>
#include <cmath>
#include <iostream>
#include <set>

using Angles = std::array<unsigned char, 8>;

Angles canonicalAngles(const Angles& angles)
{
  Angles reflected = {
    angles[1], angles[0], angles[7], angles[6],
    angles[5], angles[4], angles[3], angles[2]
  };
  auto best = angles;
  for (unsigned int shift = 0; shift < 4; shift++)
    for (const auto& source : {angles, reflected})
    {
      Angles candidate = {};
      for (unsigned int index = 0; index < 8; index++)
        candidate[index] = source[(index + 2 * shift) % 8];
      best = std::min(best, candidate);
    }
  return best;
}

int main()
{
  constexpr double Pi = 3.14159265358979323846;
  std::array<double, 541> sine = {};
  std::array<double, 181> cosine = {};
  for (unsigned int angle = 0; angle < sine.size(); angle++)
    sine[angle] = std::sin(angle * Pi / 180);
  for (unsigned int angle = 0; angle < cosine.size(); angle++)
    cosine[angle] = std::cos(angle * Pi / 180);

  std::set<Angles> quadrilaterals;
  for (unsigned int a = 1; a <= 178; a++)
    for (unsigned int b = 1; b <= 179 - a; b++)
    {
      const auto maximumG = 179 - a - b;
      for (unsigned int c = 1; c <= 179 - a; c++)
        for (unsigned int g = 1; g <= maximumG && c + g < 180 - a; g++)
        {
          const auto ratio =
              sine[g] * sine[b] / (sine[a + c + g] * sine[a + b]);
          const auto angle =
              std::atan2(ratio * sine[c], 1 - ratio * cosine[c]) * 180 / Pi;
          const auto d = static_cast<int>(std::llround(angle));
          if (d <= 0 || std::abs(angle - d) >= 1e-9)
            continue;
          if (static_cast<int>(a + g) <= d || b + d >= 180 || c + d >= 180)
            continue;

          const auto delta = 180 - a - b - g;
          const auto theta = 180 - a - c - g;
          const auto eta = a + g - d;
          quadrilaterals.insert(canonicalAngles({
            static_cast<unsigned char>(c),
            static_cast<unsigned char>(a),
            static_cast<unsigned char>(g),
            static_cast<unsigned char>(delta),
            static_cast<unsigned char>(b),
            static_cast<unsigned char>(d),
            static_cast<unsigned char>(eta),
            static_cast<unsigned char>(theta)
          }));
        }
    }

  std::cout << quadrilaterals.size() << '\n';
}
