/*
Project Euler Problem 354: Distances in a Bee's Honeycomb
https://projecteuler.net/problem=354

Answer: 58065134
*/

import java.math.BigInteger;
import java.util.Arrays;
import java.util.HashMap;
import java.util.Map;

public final class Problem0354 {
    private static final BigInteger DISTANCE =
            BigInteger.valueOf(500_000_000_000L);
    private static final BigInteger NORM_LIMIT =
            DISTANCE.multiply(DISTANCE).divide(BigInteger.valueOf(3));

    private final int[] primes;
    private final int[] splitPrimes;
    private final int[] cofactorPrefix;
    private final Map<Long, Long> familyCache = new HashMap<>();

    private Problem0354() {
        BigInteger twoFourthPowers = BigInteger.valueOf(7).pow(4)
                .multiply(BigInteger.valueOf(13).pow(4));
        int primeLimit = NORM_LIMIT.divide(twoFourthPowers)
                .sqrt().intValueExact();
        primes = primesThrough(primeLimit);
        IntBuffer split = new IntBuffer(primes.length / 2);
        for (int prime : primes) {
            if (prime % 3 == 1) {
                split.add(prime);
            }
        }
        splitPrimes = split.toArray();

        BigInteger minimumCore = twoFourthPowers
                .multiply(BigInteger.valueOf(19).pow(2));
        int cofactorLimit = NORM_LIMIT.divide(minimumCore)
                .sqrt().intValueExact();
        boolean[] valid = new boolean[cofactorLimit + 1];
        Arrays.fill(valid, true);
        valid[0] = false;
        for (int prime : primes) {
            if (prime > cofactorLimit) {
                break;
            }
            if (prime == 3 || prime % 3 == 1) {
                for (int multiple = prime; multiple <= cofactorLimit;
                     multiple += prime) {
                    valid[multiple] = false;
                }
            }
        }
        cofactorPrefix = new int[cofactorLimit + 1];
        for (int value = 1; value <= cofactorLimit; value++) {
            cofactorPrefix[value] = cofactorPrefix[value - 1]
                    + (valid[value] ? 1 : 0);
        }
    }

    private static int[] primesThrough(int limit) {
        boolean[] composite = new boolean[limit + 1];
        IntBuffer result = new IntBuffer(limit / 10);
        for (int number = 2; number <= limit; number++) {
            if (!composite[number]) {
                result.add(number);
                if ((long) number * number <= limit) {
                    for (long multiple = (long) number * number;
                         multiple <= limit; multiple += number) {
                        composite[(int) multiple] = true;
                    }
                }
            }
        }
        return result.toArray();
    }

    private long families(long limit) {
        Long cached = familyCache.get(limit);
        if (cached != null) {
            return cached;
        }
        long original = limit;
        long total = 0;
        while (limit > 0) {
            int root = (int) Math.min(integerSquareRoot(limit),
                    cofactorPrefix.length - 1L);
            total += cofactorPrefix[root];
            limit /= 3;
        }
        familyCache.put(original, total);
        return total;
    }

    private long squaredPrimeFamilies(long core, int excludedA, int excludedB) {
        long maximum = integerSquareRoot(core);
        long low = 7;
        long subtotal = 0;
        while (low <= maximum) {
            long quotient = core / (low * low);
            long high = Math.min(maximum,
                    integerSquareRoot(core / quotient));
            int count = upperBound(splitPrimes, (int) high)
                    - lowerBound(splitPrimes, (int) low);
            if (low <= excludedA && excludedA <= high) {
                count--;
            }
            if (excludedB != excludedA
                    && low <= excludedB && excludedB <= high) {
                count--;
            }
            subtotal += (long) count * families(quotient);
            low = high + 1;
        }
        return subtotal;
    }

    private long solve() {
        long total = 0;

        int first = 7;
        BigInteger firstPower = BigInteger.valueOf(first).pow(24);
        int end = upperBound(splitPrimes,
                NORM_LIMIT.divide(firstPower).sqrt().intValueExact());
        for (int index = 0; index < end; index++) {
            int second = splitPrimes[index];
            if (second != first) {
                BigInteger core = firstPower.multiply(
                        BigInteger.valueOf(second).pow(2));
                total += families(NORM_LIMIT.divide(core).longValueExact());
            }
        }

        for (int firstPrime : splitPrimes) {
            BigInteger power14 = BigInteger.valueOf(firstPrime).pow(14);
            if (power14.compareTo(NORM_LIMIT) > 0) {
                break;
            }
            long maximumSecond = integerRoot(
                    NORM_LIMIT.divide(power14), 4);
            end = upperBound(splitPrimes, (int) maximumSecond);
            for (int index = 0; index < end; index++) {
                int second = splitPrimes[index];
                if (second != firstPrime) {
                    BigInteger core = power14.multiply(
                            BigInteger.valueOf(second).pow(4));
                    total += families(
                            NORM_LIMIT.divide(core).longValueExact());
                }
            }
        }

        int firstMaximum = (int) integerRoot(
                NORM_LIMIT.divide(BigInteger.valueOf(49)), 8);
        for (int firstPrime : splitPrimes) {
            if (firstPrime > firstMaximum) {
                break;
            }
            BigInteger firstFourth = BigInteger.valueOf(firstPrime).pow(4);
            long maximumSecond = integerRoot(
                    NORM_LIMIT.divide(firstFourth.multiply(
                            BigInteger.valueOf(49))), 4);
            int start = upperBound(splitPrimes, firstPrime);
            end = upperBound(splitPrimes, (int) maximumSecond);
            for (int index = start; index < end; index++) {
                int second = splitPrimes[index];
                BigInteger coreDivisor = firstFourth.multiply(
                        BigInteger.valueOf(second).pow(4));
                long core = NORM_LIMIT.divide(coreDivisor).longValueExact();
                total += squaredPrimeFamilies(core, firstPrime, second);
            }
        }
        return total;
    }

    private static long integerSquareRoot(long value) {
        long result = (long) Math.sqrt(value);
        while ((result + 1) <= value / (result + 1)) {
            result++;
        }
        while (result > value / result) {
            result--;
        }
        return result;
    }

    private static long integerRoot(BigInteger value, int degree) {
        int bits = (value.bitLength() + degree - 1) / degree;
        long low = 0;
        long high = 1L << bits;
        while (low + 1 < high) {
            long middle = (low + high) >>> 1;
            if (BigInteger.valueOf(middle).pow(degree).compareTo(value) <= 0) {
                low = middle;
            } else {
                high = middle;
            }
        }
        return low;
    }

    private static int lowerBound(int[] values, int target) {
        int low = 0;
        int high = values.length;
        while (low < high) {
            int middle = (low + high) >>> 1;
            if (values[middle] < target) {
                low = middle + 1;
            } else {
                high = middle;
            }
        }
        return low;
    }

    private static int upperBound(int[] values, int target) {
        int low = 0;
        int high = values.length;
        while (low < high) {
            int middle = (low + high) >>> 1;
            if (values[middle] <= target) {
                low = middle + 1;
            } else {
                high = middle;
            }
        }
        return low;
    }

    public static void main(String[] args) {
        System.out.println(new Problem0354().solve());
    }

    private static final class IntBuffer {
        private int[] values;
        private int size;

        private IntBuffer(int capacity) {
            values = new int[Math.max(16, capacity)];
        }

        private void add(int value) {
            if (size == values.length) {
                values = Arrays.copyOf(values, values.length * 2);
            }
            values[size++] = value;
        }

        private int[] toArray() {
            return Arrays.copyOf(values, size);
        }
    }
}
