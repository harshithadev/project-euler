/*
Project Euler Problem 223: Almost Right-angled Triangles I
https://projecteuler.net/problem=223

Answer: 61614848
*/

#include <array>
#include <cstdint>
#include <iostream>
#include <utility>
#include <vector>

using Triangle = std::array<std::int64_t, 3>;

int main()
{
  constexpr std::int64_t PerimeterLimit = 25000000;
  std::uint64_t count = 0;
  std::vector<Triangle> stack;

  // Every solution descends from exactly one member of the (1,b,b) family
  // under these automorphisms of a^2+b^2-c^2. Generate each tree separately
  // so that the large count needs only a tiny DFS stack.
  for (std::int64_t seed = 1; 1 + 2 * seed <= PerimeterLimit; seed++)
  {
    stack.clear();
    stack.push_back({1, seed, seed});
    while (!stack.empty())
    {
      const auto [a, b, c] = stack.back();
      stack.pop_back();
      count++;

      const Triangle children[] = {
        {a - 2 * b + 2 * c,  2 * a - b + 2 * c,  2 * a - 2 * b + 3 * c},
        {a + 2 * b + 2 * c,  2 * a + b + 2 * c,  2 * a + 2 * b + 3 * c},
        {-a + 2 * b + 2 * c, -2 * a + b + 2 * c, -2 * a + 2 * b + 3 * c}
      };
      for (unsigned int index = 0; index < 3; index++)
      {
        // The first transform advances (1,b,b) to (1,b+2,b+2), which
        // belongs to another seed tree. Isosceles parents similarly make
        // the first and third transforms identical after normalization.
        if ((a == 1 && index == 0) || (a == b && index == 2))
          continue;
        auto child = children[index];
        if (child[0] > child[1])
          std::swap(child[0], child[1]);
        if (child[0] > 0
            && child[0] + child[1] + child[2] <= PerimeterLimit)
          stack.push_back(child);
      }
    }
  }

  std::cout << count << '\n';
}
