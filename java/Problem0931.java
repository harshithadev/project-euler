/*
Project Euler Problem 931: Totient Graph
https://projecteuler.net/problem=931

Answer: 128856311

A divisor-splitting prime-count/prime-sum sieve evaluates the prime-power
contribution formula for T(N) in O(sqrt(N) log log N) storage and time.
*/

import java.util.Arrays;

public class Problem0931 {
    private static final long MODULUS = 715_827_883L;
    private static final long TARGET = 1_000_000_000_000L;

    private record PrimeTables(
            int root,
            int[] primes,
            long[] values,
            long[] countSmall,
            long[] sumSmall,
            long[] countLarge,
            long[] sumLarge) {}

    private static int[] primesUpTo(int limit) {
        boolean[] composite = new boolean[limit + 1];
        int[] work = new int[limit];
        int count = 0;
        for (int value = 2; value <= limit; ++value) {
            if (!composite[value]) {
                work[count++] = value;
                if ((long) value * value <= limit) {
                    for (int multiple = value * value; multiple <= limit; multiple += value) {
                        composite[multiple] = true;
                    }
                }
            }
        }
        return Arrays.copyOf(work, count);
    }

    private static long triangular(long value) {
        long first = value;
        long second = value + 1;
        if ((first & 1L) == 0) {
            first /= 2;
        } else {
            second /= 2;
        }
        return (first % MODULUS) * (second % MODULUS) % MODULUS;
    }

    private static PrimeTables buildTables(long n) {
        int root = (int) Math.sqrt(n);
        while ((long) (root + 1) * (root + 1) <= n) {
            ++root;
        }
        while ((long) root * root > n) {
            --root;
        }
        int[] primes = primesUpTo(root);
        long[] values = new long[root + 1];
        long[] countSmall = new long[root + 1];
        long[] sumSmall = new long[root + 1];
        long[] countLarge = new long[root + 1];
        long[] sumLarge = new long[root + 1];

        for (int x = 2; x <= root; ++x) {
            countSmall[x] = x - 1L;
            sumSmall[x] = (triangular(x) - 1 + MODULUS) % MODULUS;
        }
        for (int index = 1; index <= root; ++index) {
            long value = n / index;
            values[index] = value;
            countLarge[index] = value - 1;
            sumLarge[index] = (triangular(value) - 1 + MODULUS) % MODULUS;
        }

        for (int prime : primes) {
            long square = (long) prime * prime;
            long countBefore = countSmall[prime - 1];
            long sumBefore = sumSmall[prime - 1];
            int maximumIndex = (int) Math.min(root, n / square);

            for (int index = 1; index <= maximumIndex; ++index) {
                long y = values[index] / prime;
                long countY;
                long sumY;
                if (y <= root) {
                    countY = countSmall[(int) y];
                    sumY = sumSmall[(int) y];
                } else {
                    int mapped = (int) (n / y);
                    countY = countLarge[mapped];
                    sumY = sumLarge[mapped];
                }
                countLarge[index] -= countY - countBefore;
                long difference = (sumY - sumBefore + MODULUS) % MODULUS;
                sumLarge[index] =
                        (sumLarge[index] - prime * difference % MODULUS + MODULUS)
                                % MODULUS;
            }

            for (int x = root; x >= square; --x) {
                int y = x / prime;
                countSmall[x] -= countSmall[y] - countBefore;
                long difference = (sumSmall[y] - sumBefore + MODULUS) % MODULUS;
                sumSmall[x] =
                        (sumSmall[x] - prime * difference % MODULUS + MODULUS)
                                % MODULUS;
            }
        }
        return new PrimeTables(
                root, primes, values, countSmall, sumSmall, countLarge, sumLarge);
    }

    private static long primeCount(long x, long n, PrimeTables tables) {
        return x <= tables.root()
                ? tables.countSmall()[(int) x]
                : tables.countLarge()[(int) (n / x)];
    }

    private static long primeSum(long x, long n, PrimeTables tables) {
        return x <= tables.root()
                ? tables.sumSmall()[(int) x]
                : tables.sumLarge()[(int) (n / x)];
    }

    private static long compute(long n) {
        PrimeTables tables = buildTables(n);
        int root = tables.root();
        long total = 0;

        for (int prime : tables.primes()) {
            long square = (long) prime * prime;
            long firstQuotient = n / prime;
            long secondQuotient = n / square;
            long factor = (triangular(firstQuotient)
                            - prime * triangular(secondQuotient) % MODULUS
                            + MODULUS)
                    % MODULUS;
            total = (total + (prime - 2L + MODULUS) % MODULUS * factor) % MODULUS;

            long primePower = square;
            long previousPower = prime;
            while (primePower <= n) {
                long quotient = n / primePower;
                long nextQuotient = n / (primePower * prime);
                long coefficient = (prime - 1L) * previousPower - 1;
                factor = (triangular(quotient)
                                - prime * triangular(nextQuotient) % MODULUS
                                + MODULUS)
                        % MODULUS;
                total = (total + coefficient % MODULUS * factor) % MODULUS;
                previousPower *= prime;
                if (primePower > n / prime) {
                    break;
                }
                primePower *= prime;
            }
        }

        for (int quotient = 1; quotient < root; ++quotient) {
            long high = n / quotient;
            if (high <= root) {
                break;
            }
            long low = Math.max(root + 1L, n / (quotient + 1L) + 1);
            if (low > high) {
                continue;
            }
            long sum = (primeSum(high, n, tables)
                            - primeSum(low - 1, n, tables)
                            + MODULUS)
                    % MODULUS;
            long count = primeCount(high, n, tables) - primeCount(low - 1, n, tables);
            long weighted = (sum - 2 * (count % MODULUS) + 2 * MODULUS) % MODULUS;
            total = (total + triangular(quotient) * weighted) % MODULUS;
        }
        return total;
    }

    public static void main(String[] args) {
        System.out.println(compute(TARGET));
    }
}
