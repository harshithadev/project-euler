/*
Project Euler Problem 194: Coloured Configurations
https://projecteuler.net/problem=194

Answer: 61190912
*/

#include <array>
#include <iostream>

constexpr unsigned long long Modulus = 100000000;

unsigned long long binomial(unsigned int n, unsigned int k)
{
  if (k > n)
    return 0;
  unsigned long long result = 1;
  for (unsigned int index = 1; index <= k; index++)
    result = result * (n - k + index) / index;
  return result;
}

unsigned long long unitExtensions(
    unsigned int colours, const std::array<unsigned int, 6>& differences)
{
  unsigned long long result = 0;
  for (unsigned int order = 0; order < differences.size(); order++)
    result += differences[order] * binomial(colours - 2, order);
  return result;
}

unsigned long long powerModulo(unsigned long long base, unsigned int exponent)
{
  unsigned long long result = 1;
  base %= Modulus;
  while (exponent > 0)
  {
    if (exponent & 1)
      result = result * base % Modulus;
    base = base * base % Modulus;
    exponent >>= 1;
  }
  return result;
}

int main()
{
  constexpr std::array<unsigned int, 6> DifferencesA = {0, 4, 54, 198, 264, 120};
  constexpr std::array<unsigned int, 6> DifferencesB = {0, 6, 76, 240, 288, 120};
  constexpr unsigned int TypeA = 25;
  constexpr unsigned int TypeB = 75;
  constexpr unsigned int Colours = 1984;

  // Pascal's triangle modulo 10^8 avoids constructing C(100,25).
  std::array<unsigned long long, TypeA + 1> combinations = {};
  combinations[0] = 1;
  for (unsigned int row = 1; row <= TypeA + TypeB; row++)
    for (unsigned int column = std::min(row, TypeA); column > 0; column--)
      combinations[column] =
          (combinations[column] + combinations[column - 1]) % Modulus;

  auto result = combinations[TypeA] * Colours % Modulus;
  result = result * (Colours - 1) % Modulus;
  result = result * powerModulo(unitExtensions(Colours, DifferencesA), TypeA) % Modulus;
  result = result * powerModulo(unitExtensions(Colours, DifferencesB), TypeB) % Modulus;
  std::cout << result << '\n';
}
