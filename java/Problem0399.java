/*
Project Euler Problem 399: Squarefree Fibonacci Numbers
https://projecteuler.net/problem=399

Answer: 1508395636674243,6.5e27330467
*/

import java.math.BigInteger;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.BitSet;
import java.util.List;
import java.util.Locale;

public final class Problem0399 {
    private static final long LAST_DIGITS_MODULUS = 10_000_000_000_000_000L;
    private static final int MAXIMUM_INDEX = 200_000_000;

    private Problem0399() {
    }

    private static int primeBound(int maximumIndex) {
        long current = 0;
        long following = 1;
        int result = 0;
        for (int index = 1; index < 200; index++) {
            long next = current + following;
            current = following;
            following = next;
            result = Math.max(result,
                    (int) Math.min(current, maximumIndex / index));
            if (index > 60 && maximumIndex / index <= result) {
                break;
            }
        }
        return result;
    }

    private static Sieve buildSieve(int limit) {
        int[] smallestPrimeFactor = new int[limit + 2];
        IntBuffer primes = new IntBuffer(limit / 10);
        for (int number = 2; number <= limit + 1; number++) {
            if (smallestPrimeFactor[number] == 0) {
                smallestPrimeFactor[number] = number;
                primes.add(number);
            }
            for (int index = 0; index < primes.size(); index++) {
                int prime = primes.get(index);
                long composite = (long) number * prime;
                if (composite > limit + 1L) {
                    break;
                }
                smallestPrimeFactor[(int) composite] = prime;
                if (prime == smallestPrimeFactor[number]) {
                    break;
                }
            }
        }
        return new Sieve(smallestPrimeFactor, primes.toArray());
    }

    private static long powerMod(long base, long exponent, long modulus) {
        long result = 1;
        long current = base % modulus;
        long remaining = exponent;
        while (remaining > 0) {
            if ((remaining & 1) != 0) {
                result = result * current % modulus;
            }
            current = current * current % modulus;
            remaining >>= 1;
        }
        return result;
    }

    private static long fibonacciModSmall(long index, long modulus) {
        long current = 0;
        long following = 1;
        int highestBit = 63 - Long.numberOfLeadingZeros(index);
        for (int bit = highestBit; bit >= 0; bit--) {
            long doubled = current
                    * ((2 * following - current + modulus) % modulus) % modulus;
            long odd = (current * current + following * following) % modulus;
            if (((index >> bit) & 1) != 0) {
                current = odd;
                following = (doubled + odd) % modulus;
            } else {
                current = doubled;
                following = odd;
            }
        }
        return current;
    }

    private static long fibonacciModLarge(long index, long modulus) {
        BigInteger mod = BigInteger.valueOf(modulus);
        BigInteger current = BigInteger.ZERO;
        BigInteger following = BigInteger.ONE;
        int highestBit = 63 - Long.numberOfLeadingZeros(index);
        for (int bit = highestBit; bit >= 0; bit--) {
            BigInteger doubled = current.multiply(
                    following.shiftLeft(1).subtract(current)).mod(mod);
            BigInteger odd = current.multiply(current)
                    .add(following.multiply(following)).mod(mod);
            if (((index >> bit) & 1) != 0) {
                current = odd;
                following = doubled.add(odd).mod(mod);
            } else {
                current = doubled;
                following = odd;
            }
        }
        return current.longValueExact();
    }

    private static int apparitionRank(int prime, int[] smallestPrimeFactor) {
        if (prime == 2) {
            return 3;
        }
        if (prime == 5) {
            return 5;
        }
        long legendre = powerMod(5, (prime - 1L) / 2, prime);
        int rank = legendre == 1 ? prime - 1 : prime + 1;
        int remaining = rank;
        while (remaining > 1) {
            int factor = smallestPrimeFactor[remaining];
            while (remaining % factor == 0) {
                remaining /= factor;
            }
            while (rank % factor == 0
                    && fibonacciModSmall(rank / factor, prime) == 0) {
                rank /= factor;
            }
        }
        return rank;
    }

    private static int[] forbiddenPeriods(int maximumIndex) {
        int maximumPrime = primeBound(maximumIndex);
        Sieve sieve = buildSieve(maximumPrime);
        IntBuffer periods = new IntBuffer(1024);
        for (int prime : sieve.primes()) {
            if (prime > maximumPrime) {
                break;
            }
            long period = (long) prime
                    * apparitionRank(prime, sieve.smallestPrimeFactor());
            if (period <= maximumIndex) {
                periods.add((int) period);
            }
        }

        int[] sorted = periods.toArray();
        Arrays.sort(sorted);
        List<Integer> reduced = new ArrayList<>();
        for (int period : sorted) {
            boolean redundant = false;
            for (int previous : reduced) {
                if (period % previous == 0) {
                    redundant = true;
                    break;
                }
            }
            if (!redundant) {
                reduced.add(period);
            }
        }
        int[] result = new int[reduced.size()];
        for (int index = 0; index < result.length; index++) {
            result[index] = reduced.get(index);
        }
        return result;
    }

    private static int nthSquarefreeIndex(int target, int maximumIndex,
                                          int[] periods) {
        BitSet forbidden = new BitSet(maximumIndex + 1);
        for (int period : periods) {
            for (int index = period; index <= maximumIndex; index += period) {
                forbidden.set(index);
            }
        }

        int index = 1;
        for (int count = 0; count < target; count++) {
            index = forbidden.nextClearBit(index);
            if (index > maximumIndex) {
                throw new AssertionError("Index bound is too small");
            }
            if (count + 1 < target) {
                index++;
            }
        }
        return index;
    }

    private static String formatFibonacci(int index) {
        long lastDigits = fibonacciModLarge(index, LAST_DIGITS_MODULUS);
        double logarithm = index * Math.log10((1 + Math.sqrt(5)) / 2)
                - Math.log10(5) / 2;
        long exponent = (long) Math.floor(logarithm);
        double mantissa = Math.round(
                Math.pow(10, logarithm - exponent) * 10) / 10.0;
        if (mantissa >= 10) {
            mantissa = 1.0;
            exponent++;
        }
        return String.format(Locale.ROOT, "%016d,%.1fe%d",
                lastDigits, mantissa, exponent);
    }

    public static void main(String[] args) {
        int[] periods = forbiddenPeriods(MAXIMUM_INDEX);
        int index = nthSquarefreeIndex(100_000_000, MAXIMUM_INDEX, periods);
        System.out.println(formatFibonacci(index));
    }

    private record Sieve(int[] smallestPrimeFactor, int[] primes) {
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

        private int get(int index) {
            return values[index];
        }

        private int size() {
            return size;
        }

        private int[] toArray() {
            return Arrays.copyOf(values, size);
        }
    }
}
