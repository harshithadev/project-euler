/*
Project Euler Problem 578: Integers with Decreasing Prime Powers
https://projecteuler.net/problem=578

Answer: 9219696799346

A divisor-splitting prime-counting table supports recursive enumeration of
non-increasing prime-exponent signatures without iterating to 10^13.
*/

import java.util.Arrays;
import java.util.stream.IntStream;

public class Problem0578 {
    private static final class Solver {
        private final long n;
        private final int root;
        private final int boundary;
        private final long[] smallPrimeCounts;
        private final long[] largePrimeCounts;
        private final int[] primes;

        Solver(long n) {
            this.n = n;
            root = (int) integerSquareRoot(n);
            boundary = (int) (n / root);
            smallPrimeCounts = new long[boundary];
            largePrimeCounts = new long[root];
            for (int value = 1; value <= boundary; ++value) {
                smallPrimeCounts[value - 1] = value - 1L;
            }
            for (int index = 1; index <= root; ++index) {
                largePrimeCounts[index - 1] = n / index - 1;
            }

            int[] primeWork = new int[root];
            int primeCount = 0;
            for (int prime = 2; prime <= root; ++prime) {
                long previous = smallPrimeCounts[prime - 2];
                if (smallPrimeCounts[prime - 1] <= previous) {
                    continue;
                }
                primeWork[primeCount++] = prime;
                long square = (long) prime * prime;

                int maximumLargeIndex = (int) Math.min(root, n / square);
                for (int index = 1; index <= maximumLargeIndex; ++index) {
                    long value = n / index;
                    long divided = value / prime;
                    long dividedCount = divided <= boundary
                            ? smallPrimeCounts[(int) divided - 1]
                            : largePrimeCounts[(int) (n / divided) - 1];
                    largePrimeCounts[index - 1] -= dividedCount - previous;
                }
                for (int value = boundary; value >= square; --value) {
                    smallPrimeCounts[value - 1] -=
                            smallPrimeCounts[value / prime - 1] - previous;
                }
            }
            primes = Arrays.copyOf(primeWork, primeCount);
        }

        private long primeCount(long value) {
            if (value <= 1) {
                return 0;
            }
            return value <= boundary
                    ? smallPrimeCounts[(int) value - 1]
                    : largePrimeCounts[(int) (n / value) - 1];
        }

        private long primePower(int primeIndex, int exponent, long limit) {
            long value = 1;
            int prime = primes[primeIndex];
            for (int index = 0; index < exponent; ++index) {
                if (value > limit / prime) {
                    return 0;
                }
                value *= prime;
            }
            return value;
        }

        private long pairs(int firstExponent, int secondExponent, long limit, int start) {
            if (start + 1 >= primes.length) {
                return 0;
            }
            long total = 0;
            for (int first = start; first < primes.length; ++first) {
                long firstPower = primePower(first, firstExponent, limit);
                if (firstPower == 0) {
                    break;
                }
                long remaining = limit / firstPower;
                long count;
                if (secondExponent == 1) {
                    count = primeCount(remaining);
                } else if (secondExponent == 2) {
                    count = primeCount(integerSquareRoot(remaining));
                } else if (secondExponent == 4) {
                    count = primeCount(integerSquareRoot(integerSquareRoot(remaining)));
                } else if (secondExponent == 8) {
                    count = primeCount(integerSquareRoot(
                            integerSquareRoot(integerSquareRoot(remaining))));
                } else {
                    count = first + 1L;
                    for (int second = first + 1; second < primes.length; ++second) {
                        if (primePower(second, secondExponent, remaining) == 0) {
                            break;
                        }
                        ++count;
                    }
                }
                if (count <= first + 1L) {
                    break;
                }
                total += count - first - 1L;
            }
            return total;
        }

        private long signatureCount(
                int[] signature, int length, int position, long limit, int primeIndex) {
            int remainingTerms = length - position;
            if (remainingTerms == 1) {
                int exponent = signature[position];
                long count;
                if (exponent == 1) {
                    count = primeCount(limit);
                } else if (exponent == 2) {
                    count = primeCount(integerSquareRoot(limit));
                } else if (exponent == 4) {
                    count = primeCount(integerSquareRoot(integerSquareRoot(limit)));
                } else if (exponent == 8) {
                    count = primeCount(integerSquareRoot(
                            integerSquareRoot(integerSquareRoot(limit))));
                } else {
                    count = primeIndex;
                    for (int index = primeIndex; index < primes.length; ++index) {
                        if (primePower(index, exponent, limit) == 0) {
                            break;
                        }
                        ++count;
                    }
                }
                return Math.max(0, count - primeIndex);
            }
            if (remainingTerms == 2) {
                return pairs(
                        signature[position],
                        signature[position + 1],
                        limit,
                        primeIndex);
            }

            long total = 0;
            for (int first = primeIndex; first < primes.length; ++first) {
                long minimum = 1;
                boolean valid = true;
                int maximumTerms = Math.min(remainingTerms, primes.length - first);
                for (int offset = 0; offset < maximumTerms; ++offset) {
                    long factor = primePower(
                            first + offset, signature[position + offset], limit / minimum);
                    if (factor == 0) {
                        valid = false;
                        break;
                    }
                    minimum *= factor;
                }
                if (!valid) {
                    break;
                }
                long firstPower = primePower(first, signature[position], limit);
                if (firstPower == 0) {
                    break;
                }
                total += signatureCount(
                        signature,
                        length,
                        position + 1,
                        limit / firstPower,
                        first + 1);
            }
            return total;
        }

        private long enumerate(
                long limit,
                int primeIndex,
                int exponentBound,
                int[] signature,
                int length) {
            if (primeIndex >= primes.length) {
                return 0;
            }
            long total = 0;
            long power = primes[primeIndex];
            for (int exponent = 1; exponent <= exponentBound && power <= limit; ++exponent) {
                signature[length] = exponent;
                total += signatureCount(signature, length + 1, 0, n, 0);
                total += enumerate(
                        limit / power,
                        primeIndex + 1,
                        exponent,
                        signature,
                        length + 1);
                if (power > limit / primes[primeIndex]) {
                    break;
                }
                power *= primes[primeIndex];
            }
            return total;
        }

        long solve() {
            if (primes.length == 0) {
                return 1;
            }
            int maximumExponent = 0;
            for (long power = 2; power <= n; power *= 2) {
                ++maximumExponent;
                if (power > n / 2) {
                    break;
                }
            }
            long branches = IntStream.rangeClosed(1, maximumExponent)
                    .parallel()
                    .mapToLong(exponent -> {
                        long power = 1L << Math.min(exponent, 62);
                        if (exponent >= 63) {
                            power = primePower(0, exponent, n);
                        }
                        int[] signature = new int[64];
                        signature[0] = exponent;
                        return signatureCount(signature, 1, 0, n, 0)
                                + enumerate(
                                        n / power, 1, exponent, signature, 1);
                    })
                    .sum();
            return 1 + branches;
        }
    }

    private static long integerSquareRoot(long value) {
        long root = (long) Math.sqrt(value);
        while (root + 1 <= value / (root + 1)) {
            ++root;
        }
        while (root > value / root) {
            --root;
        }
        return root;
    }

    private static boolean decreasingPrimePowers(long value) {
        int previous = Integer.MAX_VALUE;
        for (long prime = 2; prime <= value / prime; ++prime) {
            if (value % prime == 0) {
                int exponent = 0;
                while (value % prime == 0) {
                    value /= prime;
                    ++exponent;
                }
                if (exponent > previous) {
                    return false;
                }
                previous = exponent;
            }
        }
        return value <= 1 || previous >= 1;
    }

    private static long brute(long maximum) {
        long result = 0;
        for (long value = 1; value <= maximum; ++value) {
            if (decreasingPrimePowers(value)) {
                ++result;
            }
        }
        return result;
    }

    public static void main(String[] args) {
        assert new Solver(100).solve() == 94;
        assert new Solver(1_000_000).solve() == 922_052;
        assert new Solver(10_000).solve() == brute(10_000);
        System.out.println(new Solver(10_000_000_000_000L).solve());
    }
}
