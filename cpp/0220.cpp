/*
Project Euler Problem 220: Heighway Dragon
https://projecteuler.net/problem=220

Answer: 139776,963904
*/

#include <array>
#include <cstdint>
#include <iostream>

struct Effect
{
  long long x = 0;
  long long y = 0;
  unsigned int direction = 0;
  std::uint64_t steps = 0;
};

Effect apply(const Effect& state, const Effect& relative)
{
  auto dx = relative.x;
  auto dy = relative.y;
  for (unsigned int turn = 0; turn < state.direction % 4; turn++)
  {
    const auto oldDx = dx;
    dx = dy;
    dy = -oldDx;
  }
  return {
    state.x + dx,
    state.y + dy,
    (state.direction + relative.direction) % 4,
    state.steps + relative.steps
  };
}

Effect turnLeft()
{
  return {0, 0, 3, 0};
}

Effect turnRight()
{
  return {0, 0, 1, 0};
}

Effect forward()
{
  return {0, 1, 0, 1};
}

std::array<std::array<Effect, 51>, 2> effects;

Effect macroEffect(unsigned int symbol, unsigned int level)
{
  auto& cached = effects[symbol][level];
  if (level == 0 || cached.steps != 0)
    return cached;

  Effect result;
  if (symbol == 0)
  {
    result = apply(result, macroEffect(0, level - 1));
    result = apply(result, turnRight());
    result = apply(result, macroEffect(1, level - 1));
    result = apply(result, forward());
    result = apply(result, turnRight());
  }
  else
  {
    result = apply(result, turnLeft());
    result = apply(result, forward());
    result = apply(result, macroEffect(0, level - 1));
    result = apply(result, turnLeft());
    result = apply(result, macroEffect(1, level - 1));
  }
  cached = result;
  return cached;
}

void processSymbol(unsigned int symbol, unsigned int level,
                   std::uint64_t& remaining, Effect& state);

void processToken(const Effect& token, std::uint64_t& remaining, Effect& state)
{
  if (remaining == 0)
    return;
  state = apply(state, token);
  remaining -= token.steps;
}

void processSymbol(unsigned int symbol, unsigned int level,
                   std::uint64_t& remaining, Effect& state)
{
  if (remaining == 0 || level == 0)
    return;
  const auto whole = macroEffect(symbol, level);
  if (whole.steps <= remaining)
  {
    state = apply(state, whole);
    remaining -= whole.steps;
    return;
  }

  if (symbol == 0)
  {
    processSymbol(0, level - 1, remaining, state);
    processToken(turnRight(), remaining, state);
    processSymbol(1, level - 1, remaining, state);
    processToken(forward(), remaining, state);
    processToken(turnRight(), remaining, state);
  }
  else
  {
    processToken(turnLeft(), remaining, state);
    processToken(forward(), remaining, state);
    processSymbol(0, level - 1, remaining, state);
    processToken(turnLeft(), remaining, state);
    processSymbol(1, level - 1, remaining, state);
  }
}

int main()
{
  std::uint64_t remaining = 1000000000000ULL;
  Effect state;
  processToken(forward(), remaining, state);
  processSymbol(0, 50, remaining, state);
  std::cout << state.x << ',' << state.y << '\n';
}
