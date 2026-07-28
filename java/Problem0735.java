/*
Project Euler Problem 735: Divisors of 2n^2
https://projecteuler.net/problem=735

Answer: 174848216767932

Möbius inversion reduces the divisor condition to squarefree divisors of two
parameters. Quotient grouping evaluates each remaining floor sum in O(sqrt N).
*/

import java.util.stream.IntStream;

public class Problem0735 {
    private static long integerSquareRoot(long value) {
        long root = (long) Math.sqrt(value);
        while ((root + 1) * (root + 1) <= value) {
            ++root;
        }
        while (root * root > value) {
            --root;
        }
        return root;
    }

    private static int[] smallestPrimeFactors(int limit) {
        int[] factors = new int[limit + 1];
        for (int value = 2; value <= limit; ++value) {
            if (factors[value] == 0) {
                factors[value] = value;
                if ((long) value * value <= limit) {
                    for (int multiple = value * value; multiple <= limit; multiple += value) {
                        if (factors[multiple] == 0) {
                            factors[multiple] = value;
                        }
                    }
                }
            }
        }
        return factors;
    }

    private static int distinctPrimeFactors(int value, int[] spf, int[] output) {
        int count = 0;
        while (value > 1) {
            int prime = spf[value];
            output[count++] = prime;
            while (value % prime == 0) {
                value /= prime;
            }
        }
        return count;
    }

    private static long floorSumFrom(long value, long lowerBound) {
        if (lowerBound > value) {
            return 0;
        }
        long total = 0;
        if (lowerBound > value / lowerBound) {
            long maximumQuotient = value / lowerBound;
            for (long quotient = 1; quotient <= maximumQuotient; ++quotient) {
                long high = value / quotient;
                long low = value / (quotient + 1) + 1;
                if (high >= lowerBound) {
                    low = Math.max(low, lowerBound);
                    if (low <= high) {
                        total += quotient * (high - low + 1);
                    }
                }
            }
        } else {
            for (long divisor = lowerBound; divisor <= value; ) {
                long quotient = value / divisor;
                long end = value / quotient;
                total += quotient * (end - divisor + 1);
                divisor = end + 1;
            }
        }
        return total;
    }

    private static long oddContribution(int u, long n, int[] spf) {
        int[] primes = new int[10];
        int count = distinctPrimeFactors(u, spf, primes);
        long result = 0;
        for (int mask = 0; mask < 1 << count; ++mask) {
            int divisor = 1;
            int bits = 0;
            for (int index = 0; index < count; ++index) {
                if ((mask & 1 << index) != 0) {
                    divisor *= primes[index];
                    ++bits;
                }
            }
            long x = n / ((long) u * divisor);
            long lower = (u + (long) divisor - 1) / divisor;
            long term = floorSumFrom(x, lower);
            result += (bits & 1) == 0 ? term : -term;
        }
        return result;
    }

    private static long evenContribution(int value, long n, int[] spf) {
        int[] primes = new int[10];
        int count = distinctPrimeFactors(value, spf, primes);
        long result = 0;
        for (int mask = 0; mask < 1 << count; ++mask) {
            int divisor = 1;
            int bits = 0;
            boolean odd = true;
            for (int index = 0; index < count; ++index) {
                if ((mask & 1 << index) != 0) {
                    divisor *= primes[index];
                    ++bits;
                    if (primes[index] == 2) {
                        odd = false;
                    }
                }
            }
            if (!odd) {
                continue;
            }
            long x = n / ((long) value * divisor);
            long lower = (2L * value + divisor - 1) / divisor;
            if (lower <= x) {
                long oddPart = floorSumFrom(x, lower)
                        - floorSumFrom(x / 2, (lower + 1) / 2);
                result += (bits & 1) == 0 ? oddPart : -oddPart;
            }
        }
        return result;
    }

    private static long solve(long n, int[] spf, boolean parallel) {
        int oddMaximum = (int) integerSquareRoot(n);
        int evenMaximum = (int) integerSquareRoot(n / 2);
        IntStream oddStream = IntStream.rangeClosed(1, oddMaximum).filter(value -> (value & 1) != 0);
        IntStream evenStream = IntStream.rangeClosed(1, evenMaximum);
        if (parallel) {
            oddStream = oddStream.parallel();
            evenStream = evenStream.parallel();
        }
        long odd = oddStream.mapToLong(value -> oddContribution(value, n, spf)).sum();
        long even = evenStream.mapToLong(value -> evenContribution(value, n, spf)).sum();
        return odd + even;
    }

    private static long brute(long maximum) {
        long total = 0;
        for (long n = 1; n <= maximum; ++n) {
            long value = 2 * n * n;
            for (long divisor = 1; divisor <= n; ++divisor) {
                if (value % divisor == 0) {
                    ++total;
                }
            }
        }
        return total;
    }

    public static void main(String[] args) {
        long target = 1_000_000_000_000L;
        int limit = (int) integerSquareRoot(target) + 8;
        int[] spf = smallestPrimeFactors(limit);
        assert solve(15, spf, false) == 63;
        assert solve(1000, spf, false) == 15_066;
        assert solve(120, spf, false) == brute(120);
        System.out.println(solve(target, spf, true));
    }
}
