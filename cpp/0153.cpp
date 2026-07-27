/*
Project Euler Problem 153: Investigating Gaussian Integers
https://projecteuler.net/problem=153

Answer: 17971254122360635
*/

#include <cmath>
#include <iostream>
#include <numeric>
#include <unordered_map>

unsigned long long weightedDivisorSum(
    unsigned int number,
    std::unordered_map<unsigned int, unsigned long long>& cache)
{
  if (const auto found = cache.find(number); found != cache.end())
    return found->second;

  unsigned long long total = 0;
  for (unsigned int start = 1; start <= number;)
  {
    const auto quotient = number / start;
    const auto end = number / quotient;
    total += static_cast<unsigned long long>(quotient) * (start + end)
             * (end - start + 1) / 2;
    start = end + 1;
  }
  cache[number] = total;
  return total;
}

int main()
{
  constexpr unsigned int Limit = 100000000;
  std::unordered_map<unsigned int, unsigned long long> cache;
  auto total = weightedDivisorSum(Limit, cache);

  for (unsigned int real = 1; real * real * 2 <= Limit; real++)
    for (unsigned int imaginary = real;
         imaginary * imaginary <= Limit - real * real; imaginary++)
    {
      if (std::gcd(real, imaginary) != 1)
        continue;
      const auto norm = real * real + imaginary * imaginary;
      const auto directionWeight =
          real == imaginary ? 2 * real : 2 * (real + imaginary);
      total += static_cast<unsigned long long>(directionWeight)
               * weightedDivisorSum(Limit / norm, cache);
    }

  std::cout << total << '\n';
}
