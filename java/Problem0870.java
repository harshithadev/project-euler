/*
Project Euler Problem 870: Stone Game IV
https://projecteuler.net/problem=870

Answer: 229.9129353234

Tracks the exact rational transition points at which the generalized losing
base changes. Products are compared as signed 128-bit pairs without allocation.
*/

import java.math.BigDecimal;
import java.math.RoundingMode;

public class Problem0870 {
    private record Fraction(long numerator, long denominator) {}

    private record SearchResult(Fraction best, int endIndex, int bestIndex, boolean overflow) {}

    private static long gcd(long first, long second) {
        while (second != 0) {
            long remainder = first % second;
            first = second;
            second = remainder;
        }
        return first;
    }

    private static Fraction reduce(Fraction fraction) {
        long divisor = gcd(fraction.numerator(), fraction.denominator());
        return new Fraction(
                fraction.numerator() / divisor, fraction.denominator() / divisor);
    }

    private static int compareProducts(long firstA, long firstB, long secondA, long secondB) {
        long firstHigh = Math.multiplyHigh(firstA, firstB);
        long secondHigh = Math.multiplyHigh(secondA, secondB);
        int highComparison = Long.compare(firstHigh, secondHigh);
        if (highComparison != 0) {
            return highComparison;
        }
        return Long.compareUnsigned(firstA * firstB, secondA * secondB);
    }

    private static boolean less(Fraction first, Fraction second) {
        return compareProducts(
                first.numerator(),
                second.denominator(),
                second.numerator(),
                first.denominator()) < 0;
    }

    private static boolean greater(Fraction first, Fraction second) {
        return compareProducts(
                first.numerator(),
                second.denominator(),
                second.numerator(),
                first.denominator()) > 0;
    }

    private static SearchResult search(Fraction transition, int limit) {
        long[] base = new long[limit + 1];
        base[1] = 1;
        base[2] = 2;
        int distance = 1;
        Fraction best = new Fraction(0, 1);
        boolean bestSet = false;
        int bestIndex = -1;
        int endIndex = 2;

        for (int index = 3; index <= limit; ++index) {
            while (distance + 1 <= index - 1
                    && compareProducts(
                                    base[index - 1],
                                    transition.denominator(),
                                    transition.numerator(),
                                    base[index - distance - 1])
                            <= 0) {
                ++distance;
            }

            if (index - distance - 1 >= 1) {
                Fraction candidate =
                        new Fraction(base[index - 1], base[index - distance - 1]);
                if (greater(candidate, transition) && (!bestSet || less(candidate, best))) {
                    best = candidate;
                    bestSet = true;
                    bestIndex = index;
                }
            }

            long first = base[index - 1];
            long second = base[index - distance];
            if (first > Long.MAX_VALUE - second) {
                return new SearchResult(best, index - 1, bestIndex, true);
            }
            base[index] = first + second;
            endIndex = index;
        }
        return new SearchResult(best, endIndex, bestIndex, false);
    }

    private static Fraction nextTransition(Fraction transition, int initialLimit, int margin) {
        int maximumLimit = 1 << 20;
        Fraction previous = new Fraction(0, 1);
        boolean havePrevious = false;
        int limit = initialLimit;

        while (true) {
            SearchResult result = search(transition, limit);
            if (result.overflow() || limit >= maximumLimit) {
                return reduce(result.best());
            }
            if (havePrevious
                    && result.best().equals(previous)
                    && result.bestIndex() < result.endIndex() - margin) {
                return reduce(result.best());
            }
            previous = result.best();
            havePrevious = true;
            limit *= 2;
        }
    }

    private static Fraction transitionValue(int index) {
        Fraction value = new Fraction(1, 1);
        for (int current = 2; current <= index; ++current) {
            value = nextTransition(value, 6000, 64);
        }
        return value;
    }

    public static void main(String[] args) {
        assert transitionValue(1).equals(new Fraction(1, 1));
        assert transitionValue(2).equals(new Fraction(2, 1));
        assert transitionValue(22).equals(new Fraction(145, 23));

        Fraction answer = transitionValue(123_456);
        BigDecimal numerator = BigDecimal.valueOf(answer.numerator());
        BigDecimal denominator = BigDecimal.valueOf(answer.denominator());
        System.out.println(numerator.divide(denominator, 10, RoundingMode.HALF_UP));
    }
}
