/*
Project Euler Problem 157: Solving the Diophantine Equation
https://projecteuler.net/problem=157

Answer: 53490
*/

#include <cmath>
#include <iostream>
#include <numeric>
#include <vector>

unsigned int divisorCount(unsigned long long number)
{
  unsigned int total = 1;
  for (unsigned long long factor = 2; factor * factor <= number; factor++)
  {
    if (number % factor != 0)
      continue;
    unsigned int exponent = 0;
    while (number % factor == 0)
    {
      number /= factor;
      exponent++;
    }
    total *= exponent + 1;
  }
  return total * (number > 1 ? 2 : 1);
}

unsigned int solutionCount(unsigned int power)
{
  unsigned long long denominator = 1;
  for (unsigned int index = 0; index < power; index++)
    denominator *= 10;

  std::vector<unsigned long long> divisors;
  unsigned long long powerOfTwo = 1;
  for (unsigned int two = 0; two <= power; two++, powerOfTwo *= 2)
  {
    unsigned long long powerOfFive = 1;
    for (unsigned int five = 0; five <= power; five++, powerOfFive *= 5)
      divisors.push_back(powerOfTwo * powerOfFive);
  }

  unsigned int total = 0;
  for (auto x : divisors)
    for (auto y : divisors)
    {
      if (x > y || std::gcd(x, y) != 1 || denominator % (x * y) != 0)
        continue;
      total += divisorCount(denominator / (x * y) * (x + y));
    }
  return total;
}

int main()
{
  unsigned int total = 0;
  for (unsigned int power = 1; power <= 9; power++)
    total += solutionCount(power);
  std::cout << total << '\n';
}
