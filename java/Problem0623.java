/*
Project Euler Problem 623: Lambda Count
https://projecteuler.net/problem=623

Answer: 3679796
*/

import java.util.Arrays;

public final class Problem0623 {
    private static final int MODULUS = 1_000_000_007;
    private static final int LIMIT = 2_000;

    private Problem0623() {
    }

    private static int solve() {
        int maximumDepth = (LIMIT - 1) / 5;
        int[] next = new int[LIMIT + 1];
        int[] current = new int[LIMIT + 1];
        for (int depth = maximumDepth; depth >= 0; depth--) {
            int maximumSize = LIMIT - 5 * depth;
            Arrays.fill(current, 0);
            int maximumConvolution = maximumSize - 2;
            long[] convolution = new long[Math.max(0, maximumConvolution + 1)];
            for (int size = 1; size <= maximumSize; size++) {
                long value = size == 1 ? depth : 0;
                if (size >= 6) {
                    value += next[size - 5];
                }
                if (size >= 4) {
                    value += convolution[size - 2];
                }
                current[size] = (int) (value % MODULUS);
                if (maximumConvolution < size + 1) {
                    continue;
                }
                int upper = Math.min(size, maximumConvolution - size);
                for (int other = 1; other <= upper; other++) {
                    long addition = (long) current[size] * current[other]
                            % MODULUS;
                    if (other != size) {
                        addition = 2 * addition % MODULUS;
                    }
                    int index = size + other;
                    convolution[index] += addition;
                    if (convolution[index] >= MODULUS) {
                        convolution[index] %= MODULUS;
                    }
                }
            }
            int[] swap = next;
            next = current;
            current = swap;
        }
        int total = 0;
        for (int size = 1; size <= LIMIT; size++) {
            total += next[size];
            if (total >= MODULUS) {
                total -= MODULUS;
            }
        }
        return total;
    }

    public static void main(String[] args) {
        System.out.println(solve());
    }
}
