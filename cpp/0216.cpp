/*
Project Euler Problem 216: The Primality of $2n^2 - 1$
https://projecteuler.net/problem=216

Answer: 5437849

Algorithm adapted from Stephan Brumme's C++ solution:
https://euler.stephan-brumme.com/216/
*/

#define EULER_PROBLEM 216
#define EULER_EXPECTED "5437849"
#define ORIGINAL
#define main reference_main

// ////////////////////////////////////////////////////////
// # Title
// Investigating the primality of numbers of the form 2n^2-1
//
// # URL
// https://projecteuler.net/problem=216
// http://euler.stephan-brumme.com/216/
//
// # Problem
// Consider numbers `t(n)` of the form `t(n) = 2n^2-1` with `n > 1`.
// The first such numbers are 7, 17, 31, 49, 71, 97, 127 and 161.
// It turns out that only `49 = 7 * 7` and `161 = 7 * 23` are not prime.
// For `n <= 10000` there are 2202 numbers `t(n)` that are prime.
//
// How many numbers `t(n)` are prime for `n <= 50,000,000` ?
//
// # Solved by
// Stephan Brumme
// November 2017
//
// # Algorithm
// The Miller-Rabin primality test from my toolbox can easily solve this problem.
// The only drawback: it takes xyz minutes.
//
// I still can't solve this problem in under a minute but at least reduced the runtime considerably by observing that
// if `t(n) = 2n^2 - 1` is a multiple of number `k` then `t(n+k) = 2(n + k)^2 - 1` is a multiple of `k` too:
// `t(n + k) - t(n)`
// `= (2(n + k)^2 - 1) - (2n^2 - 1)`
// `=  2(n + k)^2      -  2n^2`
// `=  2(n^2 + 2nk + k^2) - 2n^2`
// `=   2n^2 + 4nk + 2k^2 - 2n^2`
// `=          4nk + 2k^2       `
// `= k * (4n + 2k)`
//
// In fact, if `t(n)` is a multiple of such `k` then not only `t(n + k)` but also `t(n + 2k)` and `t(n + 3k)` and so on are multiples of `k`.
// And that means they can't be prime - reducing the number of Miller-Rabin tests to about one fifth.
//
// I don't have a fast factorization algorithm in my toolbox yet, so I perform simple trial division to find prime factors.
// After trying several values I found that it doesn't pay off to check for prime factors larger than one million (see ''MaxSievePrime'').
// Even more, I hardly found any candidates above two millions that are divisible by a prime which wasn't already a factor of a smaller candidates (see ''FilterThreshold'').
// Both constants were heuristically determined by lots of trial'n'error.
//
// # Note
// OpenMP gives a nice speed-up but I still need about 6 minutes to find the correct result (see ''#define PARALLEL'').
// The single-thread version finishes after about 33 minutes.
// By the way: if I would use only my Miller-Rabin test (without the optimizations mentioned above), the program finishes after 55 minutes.
//
// Reading the forums, the vast majority of solvers seem to have a simple loop invoking the prime test available in Java, Mathematica, etc.
// They neither wrote the prime test nor looked for optimizations.
// In my opinion, this is a quite hard problem if you really want to stick to the "one-minute rule".
//
// Looking at the high number of solvers and the low difficulty rating I expected that I missed something big - but actually only a small number of people
// discovered/knew the most appropriate way to solve this problem, the Tonelli-Shanks algorithm.
//
// # Alternative
// The Tonelli-Shanks algorithm (which I wasn't aware of) is much faster.
// I probably should translate [Wikipedia's pseudo-code](https://en.wikipedia.org/wiki/Tonelli%E2%80%93Shanks_algorithm) to C++ and add it to my toolbox.

#include <iostream>
#include <vector>
#include <algorithm>
#include <cmath>

// ---------- copied the Miller-Rabin primality test from my toolbox ----------

// return (a*b) % modulo
unsigned long long mulmod(unsigned long long a, unsigned long long b, unsigned long long modulo)
{
  // (a * b) % modulo = (a % modulo) * (b % modulo) % modulo
  a %= modulo;
  b %= modulo;

  // fast path
  if (a <= 0xFFFFFFF && b <= 0xFFFFFFF)
    return (a * b) % modulo;

  // we might encounter overflows (slow path)
  // the number of loops depends on b, therefore try to minimize b
  if (b > a)
    std::swap(a, b);

  // bitwise multiplication
  unsigned long long result = 0;
  while (a > 0 && b > 0)
  {
    // b is odd ? a*b = a + a*(b-1)
    if (b & 1)
    {
      result += a;
      result %= modulo;
      // skip b-- because the bit-shift at the end will remove the lowest bit anyway
    }

    // b is even ? a*b = (2*a)*(b/2)
    a <<= 1;
    a  %= modulo;

    // next bit
    b >>= 1;
  }

  return result;
}


// return (base^exponent) % modulo
unsigned long long powmod(unsigned long long base, unsigned long long exponent, unsigned long long modulo)
{
  unsigned long long result = 1;
  while (exponent > 0)
  {
    // fast exponentation:
    // odd exponent ? a^b = a*a^(b-1)
    if (exponent & 1)
      result = mulmod(result, base, modulo);

    // even exponent ? a^b = (a*a)^(b/2)
    base = mulmod(base, base, modulo);
    exponent >>= 1;
  }
  return result;
}

// Miller-Rabin-test
bool isPrime(unsigned long long p)
{
  // IMPORTANT: requires mulmod(a, b, modulo) and powmod(base, exponent, modulo)

  // some code from             https://ronzii.wordpress.com/2012/03/04/miller-rabin-primality-test/
  // with optimizations from    http://ceur-ws.org/Vol-1326/020-Forisek.pdf
  // good bases can be found at http://miller-rabin.appspot.com/

  // trivial cases
  const unsigned int bitmaskPrimes2to31 = (1 <<  2) | (1 <<  3) | (1 <<  5) | (1 <<  7) |
                                          (1 << 11) | (1 << 13) | (1 << 17) | (1 << 19) |
                                          (1 << 23) | (1 << 29); // = 0x208A28Ac
  if (p < 31)
    return (bitmaskPrimes2to31 & (1 << p)) != 0;

  if (p %  2 == 0 || p %  3 == 0 || p %  5 == 0 || p % 7 == 0 || // divisible by a small prime
      p % 11 == 0 || p % 13 == 0 || p % 17 == 0)
    return false;

  if (p < 17*19) // we filtered all composite numbers < 17*19, all others below 17*19 must be prime
    return true;

  // test p against those numbers ("witnesses")
  // good bases can be found at http://miller-rabin.appspot.com/
  const unsigned int STOP = 0;
  const unsigned int TestAgainst1[] = { 377687, STOP };
  const unsigned int TestAgainst2[] = { 31, 73, STOP };
  const unsigned int TestAgainst3[] = { 2, 7, 61, STOP };
  // first three sequences are good up to 2^32
  const unsigned int TestAgainst4[] = { 2, 13, 23, 1662803, STOP };
  const unsigned int TestAgainst7[] = { 2, 325, 9375, 28178, 450775, 9780504, 1795265022, STOP };

  // good up to 2^64
  const unsigned int* testAgainst = TestAgainst7;
  // use less tests if feasible
  if (p < 5329)
    testAgainst = TestAgainst1;
  else if (p < 9080191)
    testAgainst = TestAgainst2;
  else if (p < 4759123141ULL)
    testAgainst = TestAgainst3;
  else if (p < 1122004669633ULL)
    testAgainst = TestAgainst4;

  // find p - 1 = d * 2^j
  auto d = p - 1;
  d >>= 1;
  unsigned int shift = 0;
  while ((d & 1) == 0)
  {
    shift++;
    d >>= 1;
  }

  // test p against all bases
  do
  {
    auto x = powmod(*testAgainst++, d, p);
    // is test^d % p == 1 or -1 ?
    if (x == 1 || x == p - 1)
      continue;

    // now either prime or a strong pseudo-prime
    // check test^(d*2^r) for 0 <= r < shift
    bool maybePrime = false;
    for (unsigned int r = 0; r < shift; r++)
    {
      // x = x^2 % p
      // (initial x was test^d)
      x = mulmod(x, x, p);
      // x % p == 1 => not prime
      if (x == 1)
        return false;

      // x % p == -1 => prime or an even stronger pseudo-prime
      if (x == p - 1)
      {
        // next iteration
        maybePrime = true;
        break;
      }
    }

    // not prime
    if (!maybePrime)
      return false;
  } while (*testAgainst != STOP);

  // prime
  return true;
}

// ---------- problem-specific code ----------

unsigned long long smallPowmod(unsigned long long base,
                               unsigned long long exponent,
                               unsigned long long modulo)
{
  unsigned long long result = 1;
  while (exponent > 0)
  {
    if (exponent & 1)
      result = result * base % modulo;
    base = base * base % modulo;
    exponent >>= 1;
  }
  return result;
}

// Tonelli-Shanks: return one square root of value modulo the odd prime.
unsigned long long modularSquareRoot(unsigned long long value,
                                     unsigned long long prime)
{
  if (prime % 4 == 3)
    return smallPowmod(value, (prime + 1) / 4, prime);

  unsigned long long oddPart = prime - 1;
  unsigned int powersOfTwo = 0;
  while ((oddPart & 1) == 0)
  {
    oddPart >>= 1;
    powersOfTwo++;
  }

  unsigned long long nonResidue = 2;
  while (smallPowmod(nonResidue, (prime - 1) / 2, prime) != prime - 1)
    nonResidue++;

  auto root = smallPowmod(value, (oddPart + 1) / 2, prime);
  auto remainder = smallPowmod(value, oddPart, prime);
  auto factor = smallPowmod(nonResidue, oddPart, prime);
  auto order = powersOfTwo;

  while (remainder != 1)
  {
    unsigned int index = 1;
    auto squared = remainder * remainder % prime;
    while (squared != 1)
    {
      squared = squared * squared % prime;
      index++;
    }

    const auto shift = order - index - 1;
    auto correction = smallPowmod(factor, 1ULL << shift, prime);
    root = root * correction % prime;
    factor = correction * correction % prime;
    remainder = remainder * factor % prime;
    order = index;
  }

  return root;
}

int main()
{
  unsigned int limit = 50000000;
  std::cin >> limit;

  // Every composite 2n^2-1 has a prime factor no larger than its square root.
  // For each such prime, solve 2n^2 = 1 (mod p) and strike both residue
  // classes. A packed boolean sieve keeps the 50-million-entry run compact.
  const auto maximumValue =
      2ULL * limit * static_cast<unsigned long long>(limit) - 1;
  const auto maxFactor =
      static_cast<unsigned int>(std::sqrt(static_cast<long double>(maximumValue)));

  std::vector<bool> prime(maxFactor + 1, true);
  prime[0] = prime[1] = false;
  for (unsigned long long value = 2; value * value <= maxFactor; value++)
    if (prime[value])
      for (auto multiple = value * value; multiple <= maxFactor; multiple += value)
        prime[multiple] = false;

  std::vector<bool> candidate(limit + 1, true);
  candidate[0] = false;
  if (limit >= 1)
    candidate[1] = false;

  for (unsigned int factor = 3; factor <= maxFactor; factor += 2)
  {
    if (!prime[factor])
      continue;

    // The Legendre symbol (2/p) is positive exactly for p = 1 or 7 mod 8.
    if (factor % 8 != 1 && factor % 8 != 7)
      continue;

    const auto inverseOfTwo = (factor + 1ULL) / 2;
    const auto root = modularSquareRoot(inverseOfTwo, factor);
    const unsigned int residues[] = {
      static_cast<unsigned int>(root),
      static_cast<unsigned int>(factor - root)
    };

    for (auto residue : residues)
    {
      unsigned long long first = residue;
      if (first < 2)
        first += factor;

      // Do not strike the prime value itself (for example, t(2) = 7).
      if (first <= limit && 2 * first * first - 1 == factor)
        first += factor;

      for (auto n = first; n <= limit; n += factor)
        candidate[n] = false;
    }
  }

  unsigned int count = 0;
  for (unsigned int n = 2; n <= limit; n++)
    if (candidate[n])
      count++;

  std::cout << count << std::endl;
  return 0;
}

#undef main
#include "reference_runner.hpp"
