/*
Project Euler Problem 950: Pirate Treasure
https://projecteuler.net/problem=950

Answer: 429162542

Jumps between the positions where the senior pirate survives. Exact integer
square roots avoid any floating-point decisions at interval boundaries.
*/

import java.math.BigInteger;
import java.util.Locale;

public class Problem0950 {
    private static final BigInteger MODULUS = BigInteger.valueOf(1_000_000_000L);

    private static BigInteger big(long value) {
        return BigInteger.valueOf(value);
    }

    private static long floorDivideBySquareRoot(long dividend, long radicand) {
        if (dividend <= 0) {
            return 0;
        }
        BigInteger squaredDividend = big(dividend).multiply(big(dividend));
        return squaredDividend.divide(big(radicand)).sqrt().longValueExact();
    }

    private static long ceilDivideBySquareRoot(long dividend, long radicand) {
        return dividend <= 0 ? 0 : floorDivideBySquareRoot(dividend, radicand) + 1;
    }

    private static BigInteger initialPrefixSum(long n, long coins) {
        long terms = Math.min(Math.min(n, 2 * coins + 2), 2 * coins);
        if (terms <= 0) {
            return BigInteger.ZERO;
        }
        long pairs = terms / 2;
        BigInteger pairSum = big(pairs)
                .multiply(big(coins))
                .subtract(big(pairs).multiply(big(pairs - 1)).divide(BigInteger.TWO))
                .multiply(BigInteger.TWO);
        if ((terms & 1L) != 0) {
            pairSum = pairSum.add(big(coins - pairs));
        }
        return pairSum;
    }

    private static long nextReset(long lastReset, long coins, long radicand) {
        if (coins == 0) {
            return 2 * lastReset;
        }

        long threshold = 1;
        while (threshold <= coins) {
            long quotient = coins / threshold;
            long candidate = 2 * lastReset - 2 * quotient;
            long distance = candidate - lastReset;
            if (distance > 0) {
                long bribe = ceilDivideBySquareRoot(distance, radicand);
                if (coins / bribe == quotient) {
                    return candidate;
                }
            }
            threshold = coins / quotient + 1;
        }
        return 2 * lastReset;
    }

    private static BigInteger triangular(long value) {
        BigInteger first = big(value);
        BigInteger second = big(value + 1);
        return first.multiply(second).divide(BigInteger.TWO);
    }

    private static BigInteger treasure(long n, long coins, long radicand) {
        if (n <= 0) {
            return BigInteger.ZERO;
        }

        long lastReset = 2 * coins + 2;
        if (n <= lastReset) {
            return initialPrefixSum(n, coins);
        }

        BigInteger total = initialPrefixSum(lastReset, coins);
        long remainingCoins = 0;
        while (lastReset < n) {
            long reset = nextReset(lastReset, coins, radicand);
            if (reset > n) {
                long distance = n - lastReset;
                return total
                        .add(big(distance).multiply(big(remainingCoins)))
                        .add(triangular(distance));
            }

            long distance = reset - lastReset;
            if (distance > 1) {
                total = total
                        .add(big(distance - 1).multiply(big(remainingCoins)))
                        .add(triangular(distance - 1));
            }

            long requiredVotes = (reset + 1) / 2;
            long freeVotes = distance;
            long bribes = Math.max(0, requiredVotes - freeVotes);
            long bribeSize = ceilDivideBySquareRoot(distance, radicand);
            BigInteger cost = big(bribes).multiply(big(bribeSize));
            remainingCoins = big(coins).subtract(cost).longValueExact();
            total = total.add(big(remainingCoins));
            lastReset = reset;
        }
        return total;
    }

    public static void main(String[] args) {
        assert treasure(30, 3, 3).equals(big(190));
        assert treasure(50, 3, 31).equals(big(385));
        assert treasure(1000, 101, 101).equals(big(142_427));

        long n = 10_000_000_000_000_000L;
        BigInteger total = BigInteger.ZERO;
        long powerOfTen = 1;
        for (int exponent = 1; exponent <= 6; ++exponent) {
            powerOfTen *= 10;
            long coins = powerOfTen + 1;
            total = total.add(treasure(n, coins, coins));
        }
        System.out.printf(Locale.ROOT, "%09d%n", total.mod(MODULUS).longValueExact());
    }
}
