/*
Project Euler Problem 212: Combined Volume of Cuboids
https://projecteuler.net/problem=212

Answer: 328968937309
*/

#include <cstdint>
#include <iostream>
#include <vector>

struct Event
{
  int change;
  unsigned int y0;
  unsigned int y1;
  unsigned int z0;
  unsigned int z1;
};

int main()
{
  constexpr unsigned int CuboidCount = 50000;
  constexpr unsigned int CoordinateLimit = 10400;
  std::vector<unsigned int> values(6 * CuboidCount + 1, 0);
  for (unsigned int index = 1; index <= 55; index++)
  {
    const long long raw =
        100003LL - 200003LL * index + 300007LL * index * index * index;
    values[index] = static_cast<unsigned int>((raw % 1000000 + 1000000) % 1000000);
  }
  for (unsigned int index = 56; index < values.size(); index++)
    values[index] = (values[index - 24] + values[index - 55]) % 1000000;

  std::vector<std::vector<Event>> events(CoordinateLimit);
  for (unsigned int cuboid = 0; cuboid < CuboidCount; cuboid++)
  {
    const auto index = 6 * cuboid + 1;
    const auto x0 = values[index] % 10000;
    const auto y0 = values[index + 1] % 10000;
    const auto z0 = values[index + 2] % 10000;
    const auto x1 = x0 + 1 + values[index + 3] % 399;
    const auto y1 = y0 + 1 + values[index + 4] % 399;
    const auto z1 = z0 + 1 + values[index + 5] % 399;
    events[x0].push_back({1, y0, y1, z0, z1});
    events[x1].push_back({-1, y0, y1, z0, z1});
  }

  std::vector<std::uint16_t> coverage(
      static_cast<std::size_t>(CoordinateLimit) * CoordinateLimit, 0);
  std::uint64_t coveredArea = 0;
  std::uint64_t volume = 0;
  for (unsigned int x = 0; x < CoordinateLimit; x++)
  {
    for (const auto& event : events[x])
      for (unsigned int y = event.y0; y < event.y1; y++)
      {
        auto* row = coverage.data()
                    + static_cast<std::size_t>(y) * CoordinateLimit;
        if (event.change > 0)
          for (unsigned int z = event.z0; z < event.z1; z++)
          {
            if (row[z] == 0)
              coveredArea++;
            row[z]++;
          }
        else
          for (unsigned int z = event.z0; z < event.z1; z++)
          {
            row[z]--;
            if (row[z] == 0)
              coveredArea--;
          }
      }
    volume += coveredArea;
  }

  std::cout << volume << '\n';
}
