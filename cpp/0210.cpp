/*
Project Euler Problem 210: Obtuse Angled Triangles
https://projecteuler.net/problem=210

Answer: 1598174770174689458
*/

#include <cmath>
#include <cstdint>
#include <iostream>

std::uint64_t squareRootFloor(std::uint64_t value)
{
  auto root = static_cast<std::uint64_t>(std::sqrt(static_cast<double>(value)));
  while ((root + 1) * (root + 1) <= value)
    root++;
  while (root * root > value)
    root--;
  return root;
}

std::uint64_t interiorCirclePoints(std::uint64_t parameter)
{
  const auto squaredLimit = (parameter * parameter - 1) / 2;
  const auto coordinateLimit = squareRootFloor(squaredLimit);
  std::uint64_t ordinateSum = 0;
  for (std::uint64_t coordinate = 0; coordinate <= coordinateLimit; coordinate++)
    ordinateSum += squareRootFloor(squaredLimit - coordinate * coordinate);
  return 1 + 4 * ordinateSum;
}

int main()
{
  constexpr std::uint64_t Radius = 1000000000;
  const auto parameter = Radius / 4;
  const auto halfPlanePoints = 3 * Radius * Radius / 2 + 3 * Radius / 4;
  const auto circlePoints = interiorCirclePoints(parameter);
  const auto collinearPoints = Radius - 1;
  std::cout << halfPlanePoints + circlePoints - collinearPoints << '\n';
}
