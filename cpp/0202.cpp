/*
Project Euler Problem 202: Laserbeam
https://projecteuler.net/problem=202

Answer: 1209002624
*/

#include <cstdint>
#include <iostream>
#include <vector>

std::vector<std::uint64_t> distinctPrimeFactors(std::uint64_t number)
{
  std::vector<std::uint64_t> factors;
  for (std::uint64_t candidate = 2; candidate * candidate <= number;
       candidate += candidate == 2 ? 1 : 2)
    if (number % candidate == 0)
    {
      factors.push_back(candidate);
      while (number % candidate == 0)
        number /= candidate;
    }
  if (number > 1)
    factors.push_back(number);
  return factors;
}

int main()
{
  constexpr std::uint64_t Bounces = 12017639147ULL;
  const auto span = (Bounces + 3) / 2;
  auto factors = distinctPrimeFactors(span);
  std::vector<std::uint64_t> relevant;
  for (auto factor : factors)
    if (factor != 3)
      relevant.push_back(factor);

  long long total = 0;
  for (std::uint64_t mask = 0; mask < (1ULL << relevant.size()); mask++)
  {
    std::uint64_t divisor = 1;
    long long sign = 1;
    for (std::size_t index = 0; index < relevant.size(); index++)
      if (mask & (1ULL << index))
      {
        divisor *= relevant[index];
        sign = -sign;
      }

    const auto quotientLimit = (span - 1) / divisor;
    const auto residue = 2 * (divisor % 3) % 3;
    const auto count =
        quotientLimit >= residue ? (quotientLimit - residue) / 3 + 1 : 0;
    total += sign * static_cast<long long>(count);
  }

  std::cout << total << '\n';
}
