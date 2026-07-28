/*
Project Euler Problem 648: Skipping Squares
https://projecteuler.net/problem=648

Answer: 301483197
*/

import java.util.Arrays;

public final class Problem0648 {
    private static final int DEGREE = 1_000;
    private static final long MODULUS = 1_000_000_000L;

    private Problem0648() {
    }

    private static long solve() {
        int width = DEGREE + 1;
        int[] binomial = new int[(2 * DEGREE + 1) * width];
        binomial[0] = 1;
        for (int n = 1; n <= 2 * DEGREE; n++) {
            binomial[n * width] = 1;
            int upper = Math.min(n, DEGREE);
            for (int k = 1; k <= upper; k++) {
                binomial[n * width + k] = (int) (
                        (binomial[(n - 1) * width + k]
                        + (long) binomial[(n - 1) * width + k - 1])
                        % MODULUS);
            }
        }

        long[] cumulative = new long[width];
        long[] factor = new long[width];
        long[] product = new long[width];
        long[] answer = new long[width];
        long[] nextProduct = new long[width];
        product[0] = 1;
        answer[0] = 1;

        for (int n = 1; n <= DEGREE; n++) {
            int row = 2 * (n - 1);
            int upper = Math.min(row, DEGREE);
            for (int k = 0; k <= upper; k++) {
                long coefficient = binomial[row * width + k];
                if ((k & 1) != 0 && coefficient != 0) {
                    coefficient = MODULUS - coefficient;
                }
                cumulative[k] += coefficient;
                if (cumulative[k] >= MODULUS) {
                    cumulative[k] -= MODULUS;
                }
            }

            Arrays.fill(factor, 0);
            for (int k = 1; k <= DEGREE; k++) {
                factor[k] = cumulative[k - 1];
            }
            for (int k = 2; k <= DEGREE; k++) {
                factor[k] += MODULUS - cumulative[k - 2];
                if (factor[k] >= MODULUS) {
                    factor[k] -= MODULUS;
                }
            }

            Arrays.fill(nextProduct, 0);
            for (int i = 0; i <= DEGREE; i++) {
                long left = product[i];
                if (left == 0) {
                    continue;
                }
                for (int j = 1; j <= DEGREE - i; j++) {
                    long right = factor[j];
                    if (right == 0) {
                        continue;
                    }
                    int index = i + j;
                    long addition = left * right % MODULUS;
                    nextProduct[index] += addition;
                    if (nextProduct[index] >= MODULUS) {
                        nextProduct[index] -= MODULUS;
                    }
                }
            }
            long[] swap = product;
            product = nextProduct;
            nextProduct = swap;
            for (int k = 0; k <= DEGREE; k++) {
                answer[k] += product[k];
                if (answer[k] >= MODULUS) {
                    answer[k] -= MODULUS;
                }
            }
        }
        return answer[DEGREE];
    }

    public static void main(String[] args) {
        System.out.println(solve());
    }
}
