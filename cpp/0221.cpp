/*
Project Euler Problem 221: Alexandrian Integers
https://projecteuler.net/problem=221

Answer: 1884161251122450
*/

#include <algorithm>
#include <cstdint>
#include <iostream>
#include <limits>
#include <queue>
#include <unordered_set>
#include <utility>
#include <vector>

std::uint64_t powerModulo(std::uint64_t base, std::uint64_t exponent,
                          std::uint64_t modulus)
{
  std::uint64_t result = 1;
  while (exponent > 0)
  {
    if (exponent & 1)
      result = result * base % modulus;
    base = base * base % modulus;
    exponent >>= 1;
  }
  return result;
}

std::uint64_t squareRootOfMinusOne(std::uint64_t prime)
{
  std::uint64_t nonResidue = 2;
  while (powerModulo(nonResidue, (prime - 1) / 2, prime) != prime - 1)
    nonResidue++;
  return powerModulo(nonResidue, (prime - 1) / 4, prime);
}

std::uint64_t multiplySafely(std::uint64_t left, std::uint64_t right)
{
  if (right != 0 && left > std::numeric_limits<std::uint64_t>::max() / right)
    return std::numeric_limits<std::uint64_t>::max();
  return left * right;
}

int main()
{
  constexpr unsigned int Wanted = 150000;
  constexpr unsigned int ParameterLimit = 100000;

  std::vector<bool> isPrime(ParameterLimit + 1, true);
  isPrime[0] = isPrime[1] = false;
  for (unsigned int prime = 2; prime * prime <= ParameterLimit; prime++)
    if (isPrime[prime])
      for (unsigned int multiple = prime * prime;
           multiple <= ParameterLimit; multiple += prime)
        isPrime[multiple] = false;

  std::vector<std::uint64_t> residual(ParameterLimit + 1);
  std::vector<std::vector<std::pair<std::uint64_t, unsigned int>>> factors(
      ParameterLimit + 1);
  for (unsigned int parameter = 1; parameter <= ParameterLimit; parameter++)
    residual[parameter] =
        static_cast<std::uint64_t>(parameter) * parameter + 1;

  for (unsigned int prime = 2; prime <= ParameterLimit; prime++)
  {
    if (!isPrime[prime] || (prime != 2 && prime % 4 != 1))
      continue;
    const auto root = prime == 2 ? 1 : squareRootOfMinusOne(prime);
    const unsigned int roots[] = {
      static_cast<unsigned int>(root),
      static_cast<unsigned int>(prime - root)
    };
    const auto rootCount = prime == 2 ? 1U : 2U;
    for (unsigned int rootIndex = 0; rootIndex < rootCount; rootIndex++)
      for (unsigned int parameter = roots[rootIndex];
           parameter <= ParameterLimit; parameter += prime)
      {
        if (parameter == 0)
          continue;
        unsigned int exponent = 0;
        while (residual[parameter] % prime == 0)
        {
          residual[parameter] /= prime;
          exponent++;
        }
        if (exponent > 0)
          factors[parameter].push_back({prime, exponent});
      }
  }
  for (unsigned int parameter = 1; parameter <= ParameterLimit; parameter++)
    if (residual[parameter] > 1)
      factors[parameter].push_back({residual[parameter], 1});

  std::priority_queue<std::uint64_t> smallest;
  std::unordered_set<std::uint64_t> selected;
  for (std::uint64_t parameter = 1; parameter <= ParameterLimit; parameter++)
  {
    std::vector<std::uint64_t> divisors = {1};
    for (const auto& [prime, exponent] : factors[parameter])
    {
      const auto oldSize = divisors.size();
      std::uint64_t power = 1;
      for (unsigned int count = 0; count < exponent; count++)
      {
        power *= prime;
        for (std::size_t index = 0; index < oldSize; index++)
          divisors.push_back(divisors[index] * power);
      }
    }

    const auto product = parameter * parameter + 1;
    for (auto divisor : divisors)
    {
      if (divisor * divisor > product)
        continue;
      const auto other = product / divisor;
      auto value = multiplySafely(parameter, parameter + divisor);
      value = multiplySafely(value, parameter + other);
      if (value == std::numeric_limits<std::uint64_t>::max()
          || selected.contains(value))
        continue;

      if (smallest.size() < Wanted)
      {
        smallest.push(value);
        selected.insert(value);
      }
      else if (value < smallest.top())
      {
        selected.erase(smallest.top());
        smallest.pop();
        smallest.push(value);
        selected.insert(value);
      }
    }

    if (smallest.size() == Wanted
        && 4 * parameter * parameter * parameter > smallest.top())
    {
      std::cout << smallest.top() << '\n';
      return 0;
    }
  }

  return 1;
}
