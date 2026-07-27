/*
Project Euler Problem 180: Golden Triplets
https://projecteuler.net/problem=180

Answer: 285196020571078987
*/

#include <cmath>
#include <iostream>
#include <numeric>
#include <optional>
#include <set>
#include <vector>

struct Fraction
{
  unsigned long long numerator;
  unsigned long long denominator;

  Fraction(unsigned long long top = 0, unsigned long long bottom = 1)
      : numerator(top), denominator(bottom)
  {
    const auto common = std::gcd(numerator, denominator);
    numerator /= common;
    denominator /= common;
  }

  auto operator<=>(const Fraction& other) const
  {
    return numerator * other.denominator <=> other.numerator * denominator;
  }
  bool operator==(const Fraction& other) const = default;
};

Fraction operator+(const Fraction& left, const Fraction& right)
{
  return {left.numerator * right.denominator + right.numerator * left.denominator,
          left.denominator * right.denominator};
}

Fraction operator*(const Fraction& left, const Fraction& right)
{
  return {left.numerator * right.numerator, left.denominator * right.denominator};
}

Fraction operator/(const Fraction& left, const Fraction& right)
{
  return {left.numerator * right.denominator, left.denominator * right.numerator};
}

std::optional<Fraction> rationalSquareRoot(const Fraction& value)
{
  const auto numerator =
      static_cast<unsigned long long>(std::sqrt(value.numerator));
  const auto denominator =
      static_cast<unsigned long long>(std::sqrt(value.denominator));
  if (numerator * numerator == value.numerator
      && denominator * denominator == value.denominator)
    return Fraction(numerator, denominator);
  return std::nullopt;
}

int main()
{
  constexpr unsigned int Order = 35;
  std::set<Fraction> allowed;
  for (unsigned int denominator = 2; denominator <= Order; denominator++)
    for (unsigned int numerator = 1; numerator < denominator; numerator++)
      if (std::gcd(numerator, denominator) == 1)
        allowed.emplace(numerator, denominator);

  const std::vector<Fraction> fractions(allowed.begin(), allowed.end());
  std::set<Fraction> distinctSums;
  for (std::size_t first = 0; first < fractions.size(); first++)
    for (std::size_t second = first; second < fractions.size(); second++)
    {
      const auto x = fractions[first];
      const auto y = fractions[second];
      const auto sum = x + y;
      const Fraction candidates[] = {sum, x * y / sum};
      for (const auto& z : candidates)
        if (allowed.contains(z))
          distinctSums.insert(sum + z);

      if (const auto hypotenuse = rationalSquareRoot(x * x + y * y))
        for (const auto& z : {*hypotenuse, x * y / *hypotenuse})
          if (allowed.contains(z))
            distinctSums.insert(sum + z);
    }

  unsigned long long commonDenominator = 1;
  for (const auto& value : distinctSums)
    commonDenominator = std::lcm(commonDenominator, value.denominator);
  unsigned long long numerator = 0;
  for (const auto& value : distinctSums)
    numerator += value.numerator * (commonDenominator / value.denominator);
  const auto common = std::gcd(numerator, commonDenominator);
  std::cout << numerator / common + commonDenominator / common << '\n';
}
