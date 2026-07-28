/*
Project Euler Problem 452: Long Products
https://projecteuler.net/problem=452

Answer: 345558983
*/

import java.util.Arrays;

public final class Problem0452 {
    private static final long MODULUS = 1_234_567_891L;

    private Problem0452() {
    }

    private static int solve(int maximum, int tupleLength) {
        int degree = 31 - Integer.numberOfLeadingZeros(maximum);
        IntBuffer valuesBuilder = new IntBuffer(2 * (int) Math.sqrt(maximum) + 8);
        for (int left = 1; left <= maximum;) {
            int quotient = maximum / left;
            int right = maximum / quotient;
            valuesBuilder.add(quotient);
            left = right + 1;
        }
        int[] values = valuesBuilder.toArray();
        int stateCount = values.length;
        int sqrtMaximum = (int) Math.sqrt(maximum);
        while ((long) (sqrtMaximum + 1) * (sqrtMaximum + 1) <= maximum) {
            sqrtMaximum++;
        }
        while ((long) sqrtMaximum * sqrtMaximum > maximum) {
            sqrtMaximum--;
        }

        int[] offset = new int[stateCount + 1];
        IntBuffer quotientIndices = new IntBuffer(stateCount * 8);
        IntBuffer counts = new IntBuffer(stateCount * 8);
        for (int state = 0; state < stateCount; state++) {
            int value = values[state];
            offset[state] = quotientIndices.size();
            for (int left = 1; left <= value;) {
                int quotient = value / left;
                int right = value / quotient;
                int index = quotient <= sqrtMaximum
                        ? stateCount - quotient
                        : maximum / quotient - 1;
                quotientIndices.add(index);
                counts.add(right - left + 1);
                left = right + 1;
            }
        }
        offset[stateCount] = quotientIndices.size();
        int[] indexData = quotientIndices.toArray();
        int[] countData = counts.toArray();

        long[] previous = new long[stateCount];
        long[] current = new long[stateCount];
        Arrays.fill(previous, 1);
        long[] polynomialValues = new long[degree + 1];
        polynomialValues[0] = 1;

        for (int tupleSize = 1; tupleSize <= degree; tupleSize++) {
            for (int state = 0; state < stateCount; state++) {
                long sum = 0;
                for (int position = offset[state];
                     position < offset[state + 1]; position++) {
                    sum += (long) countData[position]
                            * previous[indexData[position]] % MODULUS;
                    if (sum >= MODULUS) {
                        sum %= MODULUS;
                    }
                }
                current[state] = sum;
            }
            long[] swap = previous;
            previous = current;
            current = swap;
            polynomialValues[tupleSize] = previous[0];
        }

        long[] differences = polynomialValues.clone();
        long[] coefficients = new long[degree + 1];
        for (int order = 0; order <= degree; order++) {
            coefficients[order] = differences[0];
            for (int index = 0; index < degree - order; index++) {
                differences[index] = normalize(
                        differences[index + 1] - differences[index]);
            }
        }

        long answer = 0;
        for (int order = 0; order <= degree; order++) {
            answer = (answer + coefficients[order]
                    * chooseSmallMod(tupleLength, order)) % MODULUS;
        }
        return (int) answer;
    }

    private static long chooseSmallMod(int number, int choose) {
        if (choose > number) {
            return 0;
        }
        if (choose == 0) {
            return 1;
        }
        long[] numerators = new long[choose];
        for (int index = 0; index < choose; index++) {
            numerators[index] = number - choose + 1L + index;
        }
        for (int denominator = 2; denominator <= choose; denominator++) {
            long remaining = denominator;
            for (int index = 0; index < choose && remaining > 1; index++) {
                long divisor = gcd(numerators[index], remaining);
                if (divisor > 1) {
                    numerators[index] /= divisor;
                    remaining /= divisor;
                }
            }
        }
        long result = 1;
        for (long numerator : numerators) {
            result = result * (numerator % MODULUS) % MODULUS;
        }
        return result;
    }

    private static long gcd(long left, long right) {
        while (right != 0) {
            long remainder = left % right;
            left = right;
            right = remainder;
        }
        return left;
    }

    private static long normalize(long value) {
        value %= MODULUS;
        return value < 0 ? value + MODULUS : value;
    }

    public static void main(String[] args) {
        System.out.println(solve(1_000_000_000, 1_000_000_000));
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

        private int size() {
            return size;
        }

        private int[] toArray() {
            return Arrays.copyOf(values, size);
        }
    }
}
