/*
Project Euler Problem 192: Best Approximations
https://projecteuler.net/problem=192

Answer: 57060635927998347
*/

#include <array>
#include <cstdint>
#include <cmath>
#include <iostream>

struct BigUnsigned
{
  std::array<std::uint32_t, 8> digits = {};

  BigUnsigned(unsigned long long value = 0)
  {
    digits[0] = static_cast<std::uint32_t>(value);
    digits[1] = static_cast<std::uint32_t>(value >> 32);
  }
};

BigUnsigned operator+(const BigUnsigned& left, const BigUnsigned& right)
{
  BigUnsigned result;
  unsigned long long carry = 0;
  for (std::size_t index = 0; index < result.digits.size(); index++)
  {
    const auto sum =
        static_cast<unsigned long long>(left.digits[index]) + right.digits[index] + carry;
    result.digits[index] = static_cast<std::uint32_t>(sum);
    carry = sum >> 32;
  }
  return result;
}

BigUnsigned operator*(const BigUnsigned& left, const BigUnsigned& right)
{
  BigUnsigned result;
  for (std::size_t first = 0; first < result.digits.size(); first++)
  {
    unsigned long long carry = 0;
    for (std::size_t second = 0; first + second < result.digits.size(); second++)
    {
      const auto index = first + second;
      const auto product =
          static_cast<unsigned long long>(left.digits[first]) * right.digits[second]
          + result.digits[index] + carry;
      result.digits[index] = static_cast<std::uint32_t>(product);
      carry = product >> 32;
    }
  }
  return result;
}

bool operator<(const BigUnsigned& left, const BigUnsigned& right)
{
  for (std::size_t index = left.digits.size(); index-- > 0;)
    if (left.digits[index] != right.digits[index])
      return left.digits[index] < right.digits[index];
  return false;
}

bool operator>(const BigUnsigned& left, const BigUnsigned& right)
{
  return right < left;
}

unsigned long long bestDenominator(unsigned int number, unsigned long long bound)
{
  const auto root = static_cast<unsigned int>(std::sqrt(number));
  unsigned long long offset = 0;
  unsigned long long denominator = 1;
  unsigned long long term = root;
  unsigned long long pOlder = 0;
  unsigned long long pPrevious = 1;
  unsigned long long qOlder = 1;
  unsigned long long qPrevious = 0;

  while (true)
  {
    const auto pCurrent = term * pPrevious + pOlder;
    const auto qCurrent = term * qPrevious + qOlder;
    if (qCurrent > bound)
    {
      const auto multiplier = (bound - qOlder) / qPrevious;
      const auto pSemi = multiplier * pPrevious + pOlder;
      const auto qSemi = multiplier * qPrevious + qOlder;

      const auto semiCross = BigUnsigned(pSemi) * BigUnsigned(qPrevious);
      const auto previousCross = BigUnsigned(pPrevious) * BigUnsigned(qSemi);
      const auto midpointNumerator = semiCross + previousCross;
      const auto midpointDenominator = BigUnsigned(qSemi) * BigUnsigned(qPrevious);
      const auto leftSide = midpointNumerator * midpointNumerator;
      const auto rightSide = BigUnsigned(4ULL * number)
                             * midpointDenominator * midpointDenominator;
      const auto semiIsCloser =
          semiCross > previousCross ? leftSide < rightSide : leftSide > rightSide;
      return semiIsCloser ? qSemi : qPrevious;
    }

    pOlder = pPrevious;
    pPrevious = pCurrent;
    qOlder = qPrevious;
    qPrevious = qCurrent;
    offset = denominator * term - offset;
    denominator = (number - offset * offset) / denominator;
    term = (root + offset) / denominator;
  }
}

int main()
{
  constexpr unsigned int MaximumNumber = 100000;
  constexpr unsigned long long Bound = 1000000000000ULL;
  unsigned long long total = 0;
  for (unsigned int number = 2; number <= MaximumNumber; number++)
  {
    const auto root = static_cast<unsigned int>(std::sqrt(number));
    if (root * root != number)
      total += bestDenominator(number, Bound);
  }
  std::cout << total << '\n';
}
