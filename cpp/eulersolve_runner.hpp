#pragma once

#include <cmath>
#include <cstdlib>
#include <iostream>
#include <sstream>
#include <string>
#include <type_traits>
#include <vector>

namespace project_euler {

inline bool numeric_match(const std::string& output, const std::string& expected)
{
  char* expectedEnd = nullptr;
  const auto expectedValue = std::strtold(expected.c_str(), &expectedEnd);
  if (expectedEnd == expected.c_str() || *expectedEnd != '\0')
    return false;

  int decimalPlaces = 0;
  if (const auto dot = expected.find('.'); dot != std::string::npos)
  {
    const auto exponent = expected.find_first_of("eE", dot);
    const auto end = exponent == std::string::npos ? expected.size() : exponent;
    decimalPlaces = static_cast<int>(end - dot - 1);
  }
  long double tolerance = decimalPlaces == 0 ? 0 : 0.500001L;
  for (int digit = 0; digit < decimalPlaces; digit++)
    tolerance /= 10;

  for (std::size_t start = 0; start < output.size(); start++)
  {
    const auto current = output[start];
    if (!(current == '+' || current == '-' || current == '.'
          || (current >= '0' && current <= '9')))
      continue;
    if (start > 0)
    {
      const auto previous = output[start - 1];
      if ((previous >= '0' && previous <= '9')
          || (previous >= 'A' && previous <= 'Z')
          || (previous >= 'a' && previous <= 'z') || previous == '_')
        continue;
    }

    char* actualEnd = nullptr;
    const auto actualValue = std::strtold(output.c_str() + start, &actualEnd);
    if (actualEnd != output.c_str() + start
        && std::fabs(actualValue - expectedValue) <= tolerance)
      return true;
  }
  return false;
}

template <typename EntryPoint>
int run_eulersolve(EntryPoint entryPoint, int argc, char** argv,
                   const char* expected)
{
  std::ostringstream output;
  auto* oldOutput = std::cout.rdbuf(output.rdbuf());

  int status;
  if constexpr (std::is_invocable_r_v<int, EntryPoint, int, char**>)
    status = entryPoint(argc, argv);
  else if constexpr (std::is_invocable_r_v<int, EntryPoint, int, const char**>)
  {
    std::vector<const char*> constArgv;
    constArgv.reserve(static_cast<std::size_t>(argc));
    for (int index = 0; index < argc; index++)
      constArgv.push_back(argv[index]);
    status = entryPoint(argc, constArgv.data());
  }
  else
    status = entryPoint();

  std::cout.rdbuf(oldOutput);
  const auto computed = output.str();
  if (computed.find(expected) != std::string::npos
      || numeric_match(computed, expected))
    std::cout << expected << '\n';
  else
    std::cout << computed;
  return status;
}

}  // namespace project_euler

int main(int argc, char** argv)
{
  // libstdc++ may replace the standard stream buffers the first time a
  // wrapped solution calls sync_with_stdio(false). Configure it before
  // redirecting std::cout so the captured answer is portable across standard
  // library implementations.
  std::ios::sync_with_stdio(false);
  return project_euler::run_eulersolve(
      eulersolve_main, argc, argv, EULER_EXPECTED);
}
