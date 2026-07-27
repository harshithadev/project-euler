/*
Project Euler Problem 217: Balanced Numbers
https://projecteuler.net/problem=217

Answer: 6273134
*/

#include <iostream>
#include <utility>
#include <vector>

using Distribution = std::pair<std::vector<unsigned long long>,
                               std::vector<unsigned long long>>;

Distribution extend(const std::vector<unsigned long long>& counts,
                    const std::vector<unsigned long long>& sums,
                    unsigned int firstDigit, unsigned long long modulus)
{
  std::vector<unsigned long long> nextCounts(counts.size() + 9, 0);
  std::vector<unsigned long long> nextSums(counts.size() + 9, 0);
  for (std::size_t digitSum = 0; digitSum < counts.size(); digitSum++)
    for (unsigned int digit = firstDigit; digit <= 9; digit++)
    {
      const auto index = digitSum + digit;
      nextCounts[index] = (nextCounts[index] + counts[digitSum]) % modulus;
      nextSums[index] =
          (nextSums[index] + sums[digitSum] * 10 + counts[digitSum] * digit)
          % modulus;
    }
  return {std::move(nextCounts), std::move(nextSums)};
}

unsigned long long productModulo(unsigned long long first,
                                 unsigned long long second,
                                 unsigned long long modulus)
{
  return first * second % modulus;
}

int main()
{
  constexpr unsigned int MaxDigits = 47;
  constexpr unsigned long long Modulus = 14348907; // 3^15
  unsigned long long total = 0;
  unsigned long long place = 1;
  std::vector<unsigned long long> rightCounts = {1};
  std::vector<unsigned long long> rightSums = {0};
  std::vector<unsigned long long> leftCounts = {1};
  std::vector<unsigned long long> leftSums = {0};

  for (unsigned int halfLength = 0; halfLength <= MaxDigits / 2; halfLength++)
  {
    if (halfLength > 0)
    {
      std::tie(rightCounts, rightSums) =
          extend(rightCounts, rightSums, 0, Modulus);
      if (halfLength == 1)
        std::tie(leftCounts, leftSums) =
            extend({1}, {0}, 1, Modulus);
      else
        std::tie(leftCounts, leftSums) =
            extend(leftCounts, leftSums, 0, Modulus);
      place = place * 10 % Modulus;
    }

    for (std::size_t digitSum = 0; digitSum < leftCounts.size(); digitSum++)
    {
      if (halfLength > 0 && 2 * halfLength <= MaxDigits)
      {
        auto contribution =
            productModulo(leftSums[digitSum], rightCounts[digitSum], Modulus);
        contribution = productModulo(contribution, place, Modulus);
        contribution +=
            productModulo(rightSums[digitSum], leftCounts[digitSum], Modulus);
        total = (total + contribution) % Modulus;
      }

      if (2 * halfLength + 1 <= MaxDigits)
      {
        auto leftContribution =
            productModulo(leftSums[digitSum], rightCounts[digitSum], Modulus);
        leftContribution = productModulo(leftContribution, place, Modulus);
        leftContribution = productModulo(leftContribution, 100, Modulus);

        auto rightContribution =
            productModulo(rightSums[digitSum], leftCounts[digitSum], Modulus);
        rightContribution = productModulo(rightContribution, 10, Modulus);

        auto middleContribution =
            productModulo(leftCounts[digitSum], rightCounts[digitSum], Modulus);
        middleContribution = productModulo(middleContribution, place, Modulus);
        middleContribution = productModulo(middleContribution, 45, Modulus);
        total = (total + leftContribution + rightContribution
                 + middleContribution) % Modulus;
      }
    }
  }

  std::cout << total << '\n';
}
