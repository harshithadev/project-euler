/*
Project Euler Problem 224: Almost Right-angled Triangles II
https://projecteuler.net/problem=224

Answer: 4137330
*/

#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>

using Triangle = std::array<std::int64_t, 3>;

int main()
{
  constexpr std::int64_t PerimeterLimit = 75000000;
  std::vector<Triangle> stack = {{2, 2, 3}};
  std::uint64_t count = 0;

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
      // For isosceles parents, the first and third transforms normalize to
      // the same child; retaining only one makes the generation tree unique.
      if (a == b && index == 2)
        continue;
      auto child = children[index];
      if (child[0] > child[1])
        std::swap(child[0], child[1]);
      if (child[0] > 0
          && child[0] + child[1] + child[2] <= PerimeterLimit)
        stack.push_back(child);
    }
  }

  std::cout << count << '\n';
}
