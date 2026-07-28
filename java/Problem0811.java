/*
Project Euler Problem 811: Bitwise Recursion
https://projecteuler.net/problem=811

Answer: 327287526
*/

import java.math.BigInteger;
import java.util.ArrayList;
import java.util.List;

public final class Problem0811 {
    private static final long MODULUS = 1_000_062_031L;

    private Problem0811() {
    }

    private static List<Long> onePositions(long shift, int exponent) {
        List<Long> positions = new ArrayList<>();
        BigInteger binomial = BigInteger.ONE;
        for (int k = 0; k <= exponent; k++) {
            long value = binomial.longValueExact();
            while (value != 0) {
                int bit = Long.numberOfTrailingZeros(value);
                positions.add(k * shift + bit);
                value &= value - 1;
            }
            if (k < exponent) {
                binomial = binomial.multiply(
                        BigInteger.valueOf(exponent - k))
                        .divide(BigInteger.valueOf(k + 1L));
            }
        }
        return positions;
    }

    private static long solve(long shift, int exponent) {
        List<Long> ascending = onePositions(shift, exponent);
        int count = ascending.size();
        long[] sequence = new long[count + 1];
        sequence[0] = 1;
        for (int index = 1; index < count; index++) {
            sequence[index] = (5 * sequence[index - 1] + 3) % MODULUS;
        }
        long answer = 1;
        for (int index = 0; index < count - 1; index++) {
            long high = ascending.get(count - 1 - index);
            long low = ascending.get(count - 2 - index);
            long gap = high - low - 1;
            if (gap > 0) {
                answer = answer * power(sequence[index + 1], gap) % MODULUS;
            }
        }
        long trailingZeros = ascending.get(0);
        if (trailingZeros > 0) {
            answer = answer * power(sequence[count], trailingZeros) % MODULUS;
        }
        return answer;
    }

    private static long power(long base, long exponent) {
        long result = 1;
        long current = base;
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

    public static void main(String[] args) {
        System.out.println(solve(100_000_000_000_031L, 62));
    }
}
