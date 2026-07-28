/*
Project Euler Problem 777: Lissajous Curves
https://projecteuler.net/problem=777

Answer: 2.533018434e23

Möbius inversion counts the coprime frequency pairs. The exceptional pairs for
which 10 divides ab are handled by inclusion-exclusion on factors 2 and 5.
*/

import java.math.BigInteger;

public class Problem0777 {
    private record Inner(BigInteger count, BigInteger sumX, BigInteger sumXY) {}

    private static BigInteger big(long value) {
        return BigInteger.valueOf(value);
    }

    private static long sumFirst(long value) {
        return value * (value + 1) / 2;
    }

    private static int[] mobiusSieve(int limit) {
        int[] mobius = new int[limit + 1];
        int[] primes = new int[limit];
        boolean[] composite = new boolean[limit + 1];
        int primeCount = 0;
        mobius[1] = 1;
        for (int value = 2; value <= limit; ++value) {
            if (!composite[value]) {
                primes[primeCount++] = value;
                mobius[value] = -1;
            }
            for (int index = 0; index < primeCount; ++index) {
                int prime = primes[index];
                long product = (long) value * prime;
                if (product > limit) {
                    break;
                }
                int next = (int) product;
                composite[next] = true;
                if (value % prime == 0) {
                    mobius[next] = 0;
                    break;
                }
                mobius[next] = -mobius[value];
            }
        }
        return mobius;
    }

    private static Inner specialInner(int n, boolean needTwo, boolean needFive) {
        long totalCount = (long) n * n;
        long sum = sumFirst(n);
        BigInteger totalSumX = big(sum).multiply(big(n));
        BigInteger totalSumXY = big(sum).multiply(big(sum));
        if (!needTwo && !needFive) {
            return new Inner(big(totalCount), totalSumX, totalSumXY);
        }

        long evenCount = n / 2;
        long evenSum = 2 * sumFirst(evenCount);
        long oddCount = n - evenCount;
        long oddSum = sum - evenSum;
        long fiveCount = n / 5;
        long fiveSum = 5 * sumFirst(fiveCount);
        long notFiveCount = n - fiveCount;
        long notFiveSum = sum - fiveSum;
        long tenCount = n / 10;
        long tenSum = 10 * sumFirst(tenCount);
        long oddNotFiveCount = n - evenCount - fiveCount + tenCount;
        long oddNotFiveSum = sum - evenSum - fiveSum + tenSum;

        if (needTwo && !needFive) {
            return new Inner(
                    big(totalCount - oddCount * oddCount),
                    totalSumX.subtract(big(oddSum).multiply(big(oddCount))),
                    totalSumXY.subtract(big(oddSum).multiply(big(oddSum))));
        }
        if (needFive && !needTwo) {
            return new Inner(
                    big(totalCount - notFiveCount * notFiveCount),
                    totalSumX.subtract(big(notFiveSum).multiply(big(notFiveCount))),
                    totalSumXY.subtract(big(notFiveSum).multiply(big(notFiveSum))));
        }
        return new Inner(
                big(totalCount - oddCount * oddCount - notFiveCount * notFiveCount
                        + oddNotFiveCount * oddNotFiveCount),
                totalSumX
                        .subtract(big(oddSum).multiply(big(oddCount)))
                        .subtract(big(notFiveSum).multiply(big(notFiveCount)))
                        .add(big(oddNotFiveSum).multiply(big(oddNotFiveCount))),
                totalSumXY
                        .subtract(big(oddSum).multiply(big(oddSum)))
                        .subtract(big(notFiveSum).multiply(big(notFiveSum)))
                        .add(big(oddNotFiveSum).multiply(big(oddNotFiveSum))));
    }

    private static BigInteger signed(BigInteger value, int sign) {
        return sign > 0 ? value : value.negate();
    }

    private static BigInteger fourTimesSum(int maximum) {
        int[] mobius = mobiusSieve(maximum);
        BigInteger sumProducts = BigInteger.ZERO;
        BigInteger sumFirstCoordinates = BigInteger.ZERO;
        BigInteger specialCount = BigInteger.ZERO;
        BigInteger specialFirstCoordinates = BigInteger.ZERO;
        BigInteger specialProducts = BigInteger.ZERO;

        for (int divisor = 1; divisor <= maximum; ++divisor) {
            int sign = mobius[divisor];
            if (sign == 0) {
                continue;
            }
            int n = maximum / divisor;
            long coordinateSum = sumFirst(n);
            BigInteger divisorBig = big(divisor);
            BigInteger divisorSquared = divisorBig.multiply(divisorBig);
            BigInteger coordinateSumBig = big(coordinateSum);

            sumProducts = sumProducts.add(signed(
                    divisorSquared
                            .multiply(coordinateSumBig)
                            .multiply(coordinateSumBig),
                    sign));
            sumFirstCoordinates = sumFirstCoordinates.add(signed(
                    divisorBig.multiply(coordinateSumBig).multiply(big(n)), sign));

            Inner inner = specialInner(n, (divisor & 1) != 0, divisor % 5 != 0);
            specialCount = specialCount.add(signed(inner.count(), sign));
            specialFirstCoordinates = specialFirstCoordinates.add(signed(
                    divisorBig.multiply(inner.sumX()), sign));
            specialProducts = specialProducts.add(signed(
                    divisorSquared.multiply(inner.sumXY()), sign));
        }

        long allCoordinateSum = sumFirst(maximum);
        BigInteger products =
                sumProducts.subtract(big(2 * allCoordinateSum - 1));
        BigInteger firstCoordinates = sumFirstCoordinates
                .subtract(big(maximum))
                .subtract(big(allCoordinateSum))
                .add(BigInteger.ONE);

        long multipleOfTenCount = maximum / 10;
        long multipleOfTenSum = 10 * sumFirst(multipleOfTenCount);
        BigInteger adjustedSpecialCount =
                specialCount.subtract(big(2 * multipleOfTenCount));
        BigInteger adjustedSpecialFirst = specialFirstCoordinates
                .subtract(big(multipleOfTenCount))
                .subtract(big(multipleOfTenSum));
        BigInteger adjustedSpecialProducts =
                specialProducts.subtract(big(2 * multipleOfTenSum));

        return products.multiply(big(8))
                .subtract(firstCoordinates.multiply(big(12)))
                .subtract(adjustedSpecialProducts.multiply(big(6)))
                .add(adjustedSpecialFirst.multiply(big(6)))
                .add(adjustedSpecialCount.multiply(big(4)));
    }

    private static String scientific(BigInteger numerator, BigInteger denominator, int digits) {
        BigInteger integerPart = numerator.divide(denominator);
        int exponent = integerPart.toString().length() - 1;
        int power = digits - 1 - exponent;
        BigInteger scaledNumerator =
                power >= 0 ? numerator.multiply(BigInteger.TEN.pow(power)) : numerator;
        BigInteger scaledDenominator =
                power >= 0 ? denominator : denominator.multiply(BigInteger.TEN.pow(-power));
        BigInteger rounded = scaledNumerator
                .multiply(BigInteger.TWO)
                .add(scaledDenominator)
                .divide(scaledDenominator.multiply(BigInteger.TWO));
        if (rounded.toString().length() > digits) {
            rounded = rounded.divide(BigInteger.TEN);
            ++exponent;
        }
        String mantissa = String.format("%0" + digits + "d", rounded);
        return mantissa.charAt(0) + "." + mantissa.substring(1) + "e" + exponent;
    }

    public static void main(String[] args) {
        assert fourTimesSum(10).equals(big(6410));
        assert fourTimesSum(100).equals(big(97_026_020));
        System.out.println(scientific(fourTimesSum(1_000_000), big(4), 10));
    }
}
