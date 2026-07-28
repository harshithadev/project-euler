/*
Project Euler Problem 415: Titanic Sets
https://projecteuler.net/problem=415

Answer: 55859742
*/

import java.math.BigInteger;
import java.util.HashMap;
import java.util.Map;

public final class Problem0415 {
    private static final long MODULUS = 100_000_000L;
    private static final int TABLE_LIMIT = 25_000_000;

    private final int[] prefixZero = new int[TABLE_LIMIT + 1];
    private final int[] prefixOne = new int[TABLE_LIMIT + 1];
    private final int[] prefixTwo = new int[TABLE_LIMIT + 1];
    private final Map<Long, long[]> momentCache = new HashMap<>();

    private Problem0415() {
        buildTotientTables();
    }

    private void buildTotientTables() {
        int[] totient = new int[TABLE_LIMIT + 1];
        boolean[] composite = new boolean[TABLE_LIMIT + 1];
        int[] primes = new int[1_700_000];
        int primeCount = 0;
        totient[1] = 1;

        for (int number = 2; number <= TABLE_LIMIT; number++) {
            if (!composite[number]) {
                primes[primeCount++] = number;
                totient[number] = number - 1;
            }
            for (int index = 0; index < primeCount; index++) {
                int prime = primes[index];
                long product = (long) number * prime;
                if (product > TABLE_LIMIT) {
                    break;
                }
                int compositeNumber = (int) product;
                composite[compositeNumber] = true;
                if (number % prime == 0) {
                    totient[compositeNumber] = totient[number] * prime;
                    break;
                }
                totient[compositeNumber] = totient[number] * (prime - 1);
            }
        }

        long sumZero = 0;
        long sumOne = 0;
        long sumTwo = 0;
        for (int number = 1; number <= TABLE_LIMIT; number++) {
            long phi = totient[number];
            long residue = number % MODULUS;
            sumZero = (sumZero + phi) % MODULUS;
            sumOne = (sumOne + residue * phi) % MODULUS;
            sumTwo = (sumTwo
                    + residue * residue % MODULUS * phi) % MODULUS;
            prefixZero[number] = (int) sumZero;
            prefixOne[number] = (int) sumOne;
            prefixTwo[number] = (int) sumTwo;
        }
    }

    private long[] moments(long number) {
        if (number <= TABLE_LIMIT) {
            int index = (int) number;
            return new long[]{
                prefixZero[index], prefixOne[index], prefixTwo[index]
            };
        }
        long[] cached = momentCache.get(number);
        if (cached != null) {
            return cached;
        }

        long[] total = modularPowerSums(number);
        for (long left = 2; left <= number;) {
            long quotient = number / left;
            long right = number / quotient;
            long[] child = moments(quotient);
            long[] rightSums = modularPowerSums(right);
            long[] leftSums = modularPowerSums(left - 1);
            total[0] = normalize(total[0]
                    - (right - left + 1) % MODULUS * child[0]);
            total[1] = normalize(total[1]
                    - normalize(rightSums[0] - leftSums[0]) * child[1]);
            total[2] = normalize(total[2]
                    - normalize(rightSums[1] - leftSums[1]) * child[2]);
            left = right + 1;
        }
        momentCache.put(number, total);
        return total;
    }

    private static long[] modularPowerSums(long number) {
        long first = number;
        long second = number + 1;
        if ((first & 1) == 0) {
            first /= 2;
        } else {
            second /= 2;
        }
        long sumOne = first % MODULUS * (second % MODULUS) % MODULUS;

        first = number;
        second = number + 1;
        long third = 2 * number + 1;
        if ((first & 1) == 0) {
            first /= 2;
        } else {
            second /= 2;
        }
        if (first % 3 == 0) {
            first /= 3;
        } else if (second % 3 == 0) {
            second /= 3;
        } else {
            third /= 3;
        }
        long sumTwo = first % MODULUS * (second % MODULUS) % MODULUS
                * (third % MODULUS) % MODULUS;
        return new long[]{sumOne, sumTwo, sumOne * sumOne % MODULUS};
    }

    private long[] directionStatistics(long maximum) {
        if (maximum <= 0) {
            return new long[3];
        }
        long[] sums = moments(maximum);
        return new long[]{
            normalize(2 * sums[0] - 1),
            normalize(3 * sums[1] - 1),
            sums[2]
        };
    }

    private long titanicSetCount(long bound) {
        long side = bound + 1;
        BigInteger exponent = BigInteger.valueOf(side)
                .multiply(BigInteger.valueOf(side));
        long allSets = BigInteger.TWO.modPow(
                exponent, BigInteger.valueOf(MODULUS)).longValueExact();
        long sideMod = side % MODULUS;
        long pointsMod = sideMod * sideMod % MODULUS;
        long trivialSets = (1 + pointsMod) % MODULUS;
        if (bound < 2) {
            return normalize(allSets - trivialSets);
        }

        long sideSquared = sideMod * sideMod % MODULUS;
        long collinear = 0;
        for (long left = 2; left <= bound;) {
            long first = bound / left;
            long second = left < bound ? bound / (left + 1) : 0;
            long right = Math.min(bound / first,
                    second == 0 ? bound : bound / second - 1);

            long[] statsA = directionStatistics(first);
            long[] statsB = directionStatistics(second);
            long quadratic = normalize(statsA[2] - statsB[2]);
            long linear = normalize(sideMod
                    * normalize(statsB[1] - statsA[1])
                    - 2 * statsB[2]);
            long constant = normalize(sideSquared
                    * normalize(statsA[0] - statsB[0])
                    + sideMod * statsB[1] - statsB[2]);
            quadratic = 2 * quadratic % MODULUS;
            linear = 2 * linear % MODULUS;
            constant = normalize(2 * constant + 2 * sideMod);

            long powerLeft = powerMod(2, left);
            long powerAfter = powerMod(2, right + 1);
            long exponentialZero = normalize(powerAfter - powerLeft);
            long exponentialOne = normalize(
                    weightedPowerPrefix(right, powerAfter)
                    - weightedPowerPrefix(left - 1, powerLeft));
            long exponentialTwo = normalize(
                    weightedSquarePrefix(right, powerAfter)
                    - weightedSquarePrefix(left - 1, powerLeft));
            long exponential = (quadratic * exponentialTwo
                    + linear * exponentialOne
                    + constant * exponentialZero) % MODULUS;

            long rangeOne = normalize(
                    powerSumOne(right) - powerSumOne(left - 1));
            long rangeTwo = normalize(
                    powerSumTwo(right) - powerSumTwo(left - 1));
            long rangeThree = normalize(
                    powerSumThree(right) - powerSumThree(left - 1));
            long plain = (quadratic
                    * ((rangeThree + rangeTwo) % MODULUS)
                    + linear * ((rangeTwo + rangeOne) % MODULUS)
                    + constant * ((rangeOne
                    + (right - left + 1) % MODULUS) % MODULUS)) % MODULUS;
            collinear = normalize(collinear + exponential - plain);
            left = right + 1;
        }
        return normalize(allSets - trivialSets - collinear);
    }

    private static long weightedPowerPrefix(long number, long nextPower) {
        if (number < 0) {
            return 0;
        }
        return normalize(normalize(number - 1) * nextPower + 2);
    }

    private static long weightedSquarePrefix(long number, long nextPower) {
        if (number < 0) {
            return 0;
        }
        long residue = number % MODULUS;
        long coefficient = normalize(residue * residue
                - 2 * residue + 3);
        return normalize(coefficient * nextPower - 6);
    }

    private static long powerSumOne(long number) {
        if (number <= 0) {
            return 0;
        }
        long first = number;
        long second = number + 1;
        if ((first & 1) == 0) {
            first /= 2;
        } else {
            second /= 2;
        }
        return first % MODULUS * (second % MODULUS) % MODULUS;
    }

    private static long powerSumTwo(long number) {
        if (number <= 0) {
            return 0;
        }
        long first = number;
        long second = number + 1;
        long third = 2 * number + 1;
        if ((first & 1) == 0) {
            first /= 2;
        } else {
            second /= 2;
        }
        if (first % 3 == 0) {
            first /= 3;
        } else if (second % 3 == 0) {
            second /= 3;
        } else {
            third /= 3;
        }
        return first % MODULUS * (second % MODULUS) % MODULUS
                * (third % MODULUS) % MODULUS;
    }

    private static long powerSumThree(long number) {
        long triangular = powerSumOne(number);
        return triangular * triangular % MODULUS;
    }

    private static long powerMod(long base, long exponent) {
        long result = 1;
        long current = base % MODULUS;
        long remaining = exponent;
        while (remaining > 0) {
            if ((remaining & 1) != 0) {
                result = result * current % MODULUS;
            }
            current = current * current % MODULUS;
            remaining >>= 1;
        }
        return result;
    }

    private static long normalize(long value) {
        value %= MODULUS;
        return value < 0 ? value + MODULUS : value;
    }

    public static void main(String[] args) {
        Problem0415 solver = new Problem0415();
        assert solver.titanicSetCount(1) == 11;
        assert solver.titanicSetCount(2) == 494;
        assert solver.titanicSetCount(4) == 33_554_178;
        assert solver.titanicSetCount(111) == 13_500_401;
        assert solver.titanicSetCount(100_000) == 63_259_062;
        System.out.println(solver.titanicSetCount(100_000_000_000L));
    }
}
