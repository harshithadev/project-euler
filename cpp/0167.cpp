/*
Project Euler Problem 167: Investigating Ulam Sequences
https://projecteuler.net/problem=167

Answer: 3916160068885
*/

#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <vector>

unsigned long long ulamTerm(unsigned int secondTerm, unsigned long long index)
{
  const unsigned int width = secondTerm + 1;
  std::uint64_t state = 0;
  for (unsigned int bit = 0; bit < width; bit++)
    if (secondTerm <= 2 * bit + 1 && 2 * bit + 1 <= 2 * secondTerm + 1)
      state |= 1ULL << bit;

  std::unordered_map<std::uint64_t, std::size_t> seen;
  std::vector<unsigned int> generated;
  while (!seen.contains(state))
  {
    seen[state] = generated.size();
    const auto oldest = state & 1;
    const auto newest = (state >> (width - 1)) & 1;
    generated.push_back(oldest);
    state = (state >> 1) | ((oldest ^ newest) << (width - 1));
  }

  const auto cycleStart = seen[state];
  const auto period = generated.size() - cycleStart;
  const auto secondEvenPosition = (secondTerm + 7) / 2;
  unsigned long long oddRank;
  if (index == 1)
    return 2;
  if (index < secondEvenPosition)
    oddRank = index - 1;
  else if (index == secondEvenPosition)
    return 2 * secondTerm + 2;
  else
    oddRank = index - 2;

  std::vector<std::size_t> preperiodPositions;
  std::vector<std::size_t> cyclePositions;
  for (std::size_t position = 0; position < cycleStart; position++)
    if (generated[position])
      preperiodPositions.push_back(position);
  for (std::size_t position = cycleStart; position < generated.size(); position++)
    if (generated[position])
      cyclePositions.push_back(position - cycleStart);

  unsigned long long oddIndex;
  if (oddRank <= preperiodPositions.size())
    oddIndex = preperiodPositions[oddRank - 1];
  else
  {
    oddRank -= preperiodPositions.size();
    const auto repetitions = (oddRank - 1) / cyclePositions.size();
    const auto offset = (oddRank - 1) % cyclePositions.size();
    oddIndex = cycleStart + repetitions * period + cyclePositions[offset];
  }
  return 2 * oddIndex + 1;
}

int main()
{
  unsigned long long total = 0;
  for (unsigned int second = 5; second <= 21; second += 2)
    total += ulamTerm(second, 100000000000ULL);
  std::cout << total << '\n';
}
