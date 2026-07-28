/*
Project Euler Problem 438: Integer Part of Polynomial Equation's Solutions
https://projecteuler.net/problem=438

Answer: 2046409616809
*/

import java.util.ArrayList;
import java.util.List;

public final class Problem0438 {
    private static final double EPSILON = 1.0e-9;
    private static final int SIZE = 7;
    private static final int DIRECT_DEPTH = 2;
    private static final int[] LOWER = {1, 28, 322, 1960, 6769, 13132, 13068, 5040};
    private static final int[] UPPER = {1, 35, 511, 4025, 18424, 48860, 69264, 40320};

    private final SystemOfBounds[] systems = new SystemOfBounds[SIZE + 2];
    private final int[] values = new int[SIZE];
    private long answer;

    private Problem0438() {
        SystemOfBounds base = new SystemOfBounds();
        for (int point = 1; point <= SIZE + 1; point++) {
            double[] coefficients = new double[SIZE + 1];
            coefficients[SIZE] = 1;
            for (int index = SIZE - 1; index >= 0; index--) {
                coefficients[index] = -point * coefficients[index + 1];
            }
            if ((point & 1) == 1) {
                for (int index = 0; index < coefficients.length; index++) {
                    coefficients[index] = -coefficients[index];
                }
            }
            base.equal.add(coefficients);
        }
        systems[SIZE + 1] = base;
        for (int depth = SIZE; depth > DIRECT_DEPTH; depth--) {
            systems[depth] = eliminateOne(systems[depth + 1]);
        }
    }

    private static SystemOfBounds eliminateOne(SystemOfBounds input) {
        SystemOfBounds output = new SystemOfBounds();
        for (double[] equality : input.equal) {
            output.addConstraint(equality);
        }
        for (double[] lower : input.lower) {
            for (double[] upper : input.upper) {
                double[] difference = new double[lower.length];
                for (int index = 0; index < difference.length; index++) {
                    difference[index] = lower[index] - upper[index];
                }
                output.addConstraint(difference);
            }
        }
        return output;
    }

    private Range inferRange(SystemOfBounds system, int assigned) {
        for (double[] equality : system.equal) {
            if (evaluate(equality, assigned) > EPSILON) {
                return new Range(1, 0);
            }
        }
        int low = -1_000_000_000;
        int high = 1_000_000_000;
        for (double[] lower : system.lower) {
            low = Math.max(low, (int) Math.ceil(evaluate(lower, assigned) - EPSILON));
        }
        for (double[] upper : system.upper) {
            high = Math.min(high, (int) Math.floor(evaluate(upper, assigned) + EPSILON));
        }
        return new Range(low, high);
    }

    private double evaluate(double[] coefficients, int assigned) {
        double value = coefficients[0];
        for (int index = 0; index < assigned; index++) {
            value += coefficients[index + 1] * values[index];
        }
        return value;
    }

    private boolean validEndpoint(int assigned, int last) {
        values[assigned] = last;
        for (int point = 1; point <= SIZE + 1; point++) {
            int value = 1;
            for (int index = 0; index < SIZE; index++) {
                value = point * value
                        + ((index & 1) == 1 ? values[index] : -values[index]);
            }
            if (value == 0) {
                int derivative = SIZE;
                for (int index = 0; index < SIZE - 1; index++) {
                    derivative = point * derivative + (SIZE - index - 1)
                            * ((index & 1) == 1 ? values[index] : -values[index]);
                }
                if (((SIZE + point) & 1) == 1
                        ? derivative >= 0 : derivative <= 0) {
                    return false;
                }
            }
        }
        return true;
    }

    private void search(int depth) {
        int low = LOWER[depth];
        int high = UPPER[depth] - 1;
        if (depth > DIRECT_DEPTH) {
            Range inferred = inferRange(systems[depth], depth - 1);
            low = Math.max(low, inferred.low());
            high = Math.min(high, inferred.high());
        }
        if (low > high) {
            return;
        }

        if (depth == SIZE) {
            while (low <= high && !validEndpoint(depth - 1, low)) {
                low++;
            }
            while (low <= high && !validEndpoint(depth - 1, high)) {
                high--;
            }
            if (low > high) {
                return;
            }
            long count = high - low + 1L;
            long coefficientSum = count * (low + (long) high) / 2;
            long prefixSum = 0;
            for (int index = 0; index < depth - 1; index++) {
                prefixSum += values[index];
            }
            answer += coefficientSum + prefixSum * count;
            return;
        }

        for (int value = low; value <= high; value++) {
            values[depth - 1] = value;
            search(depth + 1);
        }
    }

    private long solve() {
        search(1);
        return answer;
    }

    public static void main(String[] args) {
        System.out.println(new Problem0438().solve());
    }

    private static final class SystemOfBounds {
        private final List<double[]> lower = new ArrayList<>();
        private final List<double[]> upper = new ArrayList<>();
        private final List<double[]> equal = new ArrayList<>();

        private void addConstraint(double[] original) {
            double coefficient = -original[original.length - 1];
            double[] reduced = new double[original.length - 1];
            System.arraycopy(original, 0, reduced, 0, reduced.length);
            if (Math.abs(coefficient) < EPSILON) {
                equal.add(reduced);
                return;
            }
            for (int index = 0; index < reduced.length; index++) {
                reduced[index] /= coefficient;
            }
            if (coefficient > EPSILON) {
                lower.add(reduced);
            } else {
                upper.add(reduced);
            }
        }
    }

    private record Range(int low, int high) {
    }
}
