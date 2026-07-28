/*
Project Euler Problem 591: Best Approximations by Quadratic Integers
https://projecteuler.net/problem=591

Answer: 526007984625966

Uses the alpha-numeration associated with the periodic continued fraction of
sqrt(d) to find the closest feasible positive and negative coefficients.
*/

import java.math.BigDecimal;
import java.math.BigInteger;
import java.math.MathContext;
import java.math.RoundingMode;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

public class Problem0591 {
    private static final MathContext CONTEXT = new MathContext(170, RoundingMode.HALF_EVEN);
    private static final BigDecimal ONE = BigDecimal.ONE;

    private record ContinuedFraction(int integerPart, List<Integer> period) {}

    private record Approximation(long a, long b, BigDecimal error) {}

    private static BigDecimal decimal(BigInteger value) {
        return new BigDecimal(value);
    }

    private static BigDecimal fraction(BigDecimal value) {
        return value.subtract(value.setScale(0, RoundingMode.FLOOR), CONTEXT);
    }

    private static int ceiling(BigDecimal value) {
        return value.setScale(0, RoundingMode.CEILING).intValueExact();
    }

    private static BigDecimal pi() {
        BigDecimal constant = BigDecimal.valueOf(426_880)
                .multiply(BigDecimal.valueOf(10_005).sqrt(CONTEXT), CONTEXT);
        BigInteger multiplier = BigInteger.ONE;
        BigInteger linear = BigInteger.valueOf(13_591_409);
        BigInteger exponential = BigInteger.ONE;
        long k = 6;
        BigDecimal series = decimal(linear);
        for (int index = 1; index < 15; ++index) {
            BigInteger cubicTerm = BigInteger.valueOf(k * k * k - 16 * k);
            multiplier = multiplier
                    .multiply(cubicTerm)
                    .divide(BigInteger.valueOf((long) index * index * index));
            linear = linear.add(BigInteger.valueOf(545_140_134));
            exponential = exponential.multiply(BigInteger.valueOf(-262_537_412_640_768_000L));
            series = series.add(
                    decimal(multiplier.multiply(linear)).divide(decimal(exponential), CONTEXT),
                    CONTEXT);
            k += 12;
        }
        return constant.divide(series, CONTEXT);
    }

    private static boolean isSquare(int value) {
        int root = (int) Math.sqrt(value);
        return root * root == value;
    }

    private static ContinuedFraction continuedFraction(int value) {
        int integerPart = (int) Math.sqrt(value);
        int m = 0;
        int denominator = 1;
        int term = integerPart;
        List<Integer> period = new ArrayList<>();
        do {
            m = denominator * term - m;
            denominator = (value - m * m) / denominator;
            term = (integerPart + m) / denominator;
            period.add(term);
        } while (term != 2 * integerPart);
        return new ContinuedFraction(integerPart, period);
    }

    private static long bestPositive(
            BigDecimal alpha, BigDecimal beta, long bound, List<Integer> period) {
        if (bound <= 0) {
            return 0;
        }

        List<Integer> partialQuotients = new ArrayList<>();
        partialQuotients.add(0);
        List<BigInteger> denominators = new ArrayList<>();
        denominators.add(BigInteger.ONE);
        BigInteger denominatorMinusOne = BigInteger.ZERO;
        List<BigDecimal> deltas = new ArrayList<>();
        deltas.add(alpha);
        BigDecimal deltaMinusOne = ONE;
        int extra = 6;
        for (int index = 1; index <= 500; ++index) {
            int quotient = period.get((index - 1) % period.size());
            partialQuotients.add(quotient);
            BigInteger denominator = denominators.get(index - 1)
                    .multiply(BigInteger.valueOf(quotient))
                    .add(denominatorMinusOne);
            denominatorMinusOne = denominators.get(index - 1);
            denominators.add(denominator);

            BigDecimal delta = index == 1
                    ? deltaMinusOne.subtract(
                            alpha.multiply(BigDecimal.valueOf(quotient), CONTEXT), CONTEXT)
                    : deltas.get(index - 2)
                            .subtract(
                                    deltas.get(index - 1)
                                            .multiply(BigDecimal.valueOf(quotient), CONTEXT),
                                    CONTEXT);
            deltas.add(delta);
            if (denominator.compareTo(BigInteger.valueOf(bound)) > 0 && --extra <= 0) {
                break;
            }
        }

        List<Integer> digits = new ArrayList<>();
        digits.add(0);
        BigDecimal remainder = beta;
        for (int index = 1; index < partialQuotients.size(); ++index) {
            int digit = ceiling(remainder.divide(deltas.get(index - 1), CONTEXT));
            digit = Math.max(0, Math.min(digit, partialQuotients.get(index)));
            digits.add(digit);
            remainder = deltas.get(index - 1)
                    .multiply(BigDecimal.valueOf(digit), CONTEXT)
                    .subtract(remainder, CONTEXT);
        }

        List<BigInteger> prefix = new ArrayList<>();
        prefix.add(BigInteger.ZERO);
        BigInteger running = BigInteger.ZERO;
        for (int index = 1; index < digits.size(); ++index) {
            running = running.add(
                    denominators.get(index - 1).multiply(BigInteger.valueOf(digits.get(index))));
            prefix.add(running);
        }

        BigInteger maximum = BigInteger.valueOf(bound);
        Set<Long> right = new HashSet<>();
        right.add(0L);
        for (int k = 1; 2 * k < digits.size(); ++k) {
            int even = 2 * k;
            int odd = even - 1;
            BigInteger base = prefix.get(odd);
            BigInteger step = denominators.get(odd);
            for (int j = 0; j < digits.get(even); ++j) {
                BigInteger candidate = base.add(step.multiply(BigInteger.valueOf(j)));
                if (candidate.signum() >= 0 && candidate.compareTo(maximum) <= 0) {
                    right.add(candidate.longValueExact());
                }
            }
        }

        Set<Long> left = new HashSet<>();
        left.add(0L);
        for (int k = 0; 2 * k + 1 < digits.size(); ++k) {
            int even = 2 * k;
            int odd = even + 1;
            BigInteger base = prefix.get(even);
            BigInteger step = denominators.get(even);
            for (int j = 0; j < digits.get(odd); ++j) {
                BigInteger candidate = base.add(step.multiply(BigInteger.valueOf(j)));
                if (candidate.signum() >= 0 && candidate.compareTo(maximum) <= 0) {
                    left.add(candidate.longValueExact());
                }
            }
        }

        long bestRight = 0;
        BigDecimal bestRightGap = ONE;
        for (long candidate : right) {
            BigDecimal point =
                    fraction(alpha.multiply(BigDecimal.valueOf(candidate), CONTEXT));
            BigDecimal gap = point.subtract(beta, CONTEXT);
            if (gap.signum() < 0) {
                gap = gap.add(ONE, CONTEXT);
            }
            if (gap.compareTo(bestRightGap) < 0) {
                bestRightGap = gap;
                bestRight = candidate;
            }
        }

        long bestLeft = 0;
        BigDecimal bestLeftGap = ONE;
        for (long candidate : left) {
            BigDecimal point =
                    fraction(alpha.multiply(BigDecimal.valueOf(candidate), CONTEXT));
            BigDecimal gap = beta.subtract(point, CONTEXT);
            if (gap.signum() < 0) {
                gap = gap.add(ONE, CONTEXT);
            }
            if (gap.compareTo(bestLeftGap) < 0) {
                bestLeftGap = gap;
                bestLeft = candidate;
            }
        }
        return bestRightGap.compareTo(bestLeftGap) < 0 ? bestRight : bestLeft;
    }

    private static Approximation candidate(
            long b, long bound, BigDecimal pi, BigDecimal squareRoot) {
        BigDecimal realA =
                pi.subtract(BigDecimal.valueOf(b).multiply(squareRoot, CONTEXT), CONTEXT);
        long a = realA.setScale(0, RoundingMode.HALF_EVEN).longValueExact();
        a = Math.max(-bound, Math.min(bound, a));
        BigDecimal error = BigDecimal.valueOf(a)
                .add(BigDecimal.valueOf(b).multiply(squareRoot, CONTEXT), CONTEXT)
                .subtract(pi, CONTEXT)
                .abs();
        return new Approximation(a, b, error);
    }

    private static Approximation approximate(int d, long bound, BigDecimal pi, BigDecimal betaPi) {
        BigDecimal squareRoot = BigDecimal.valueOf(d).sqrt(CONTEXT);
        ContinuedFraction fraction = continuedFraction(d);
        BigDecimal alpha =
                squareRoot.subtract(BigDecimal.valueOf(fraction.integerPart()), CONTEXT);
        long positiveBound = BigDecimal.valueOf(bound)
                .add(pi, CONTEXT)
                .divide(squareRoot, CONTEXT)
                .setScale(0, RoundingMode.FLOOR)
                .longValueExact();
        long negativeBound = BigDecimal.valueOf(bound)
                .subtract(pi, CONTEXT)
                .divide(squareRoot, CONTEXT)
                .setScale(0, RoundingMode.FLOOR)
                .longValueExact();
        positiveBound = Math.max(0, Math.min(bound, positiveBound));
        negativeBound = Math.max(0, Math.min(bound, negativeBound));

        long positive = bestPositive(alpha, betaPi, positiveBound, fraction.period());
        long negative =
                -bestPositive(alpha, ONE.subtract(betaPi, CONTEXT), negativeBound, fraction.period());
        Approximation first = candidate(positive, bound, pi, squareRoot);
        Approximation second = candidate(negative, bound, pi, squareRoot);
        return second.error().compareTo(first.error()) < 0 ? second : first;
    }

    public static void main(String[] args) {
        BigDecimal pi = pi();
        BigDecimal beta = fraction(pi);
        assert approximate(2, 10, pi, beta).a() == 6;
        assert approximate(2, 10, pi, beta).b() == -2;
        assert approximate(5, 100, pi, beta).a() == -55;
        assert approximate(5, 100, pi, beta).b() == 26;
        assert approximate(7, 1_000_000, pi, beta).a() == 560_323;
        assert approximate(7, 1_000_000, pi, beta).b() == -211_781;
        assert approximate(2, 10_000_000_000_000L, pi, beta).a() == -6_188_084_046_055L;

        long answer = 0;
        for (int d = 2; d < 100; ++d) {
            if (!isSquare(d)) {
                answer += Math.abs(approximate(
                                d, 10_000_000_000_000L, pi, beta)
                        .a());
            }
        }
        System.out.println(answer);
    }
}
