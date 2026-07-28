/*
Project Euler Problem 729: Range of Periodic Sequence
https://projecteuler.net/problem=729

Answer: 308896374.2502

Enumerates binary Lyndon necklaces and reconstructs each periodic orbit through
the two inverse branches of x -> x - 1/x.
*/

import java.util.Locale;

public class Problem0729 {
    private static int length;
    private static int[] word;
    private static long generated;
    private static double total;
    private static double compensation;

    private static void add(double value) {
        double corrected = value - compensation;
        double updated = total + corrected;
        compensation = (updated - total) - corrected;
        total = updated;
    }

    private static void handleNecklace() {
        ++generated;
        double x = 0.0;
        for (int iteration = 0; iteration < 3; ++iteration) {
            double y = x;
            double derivative = 1.0;
            for (int i = 1; i <= length; ++i) {
                double root = Math.sqrt(y * y + 4.0);
                if (word[i] == 0) {
                    derivative *= 0.5 * (1.0 + y / root);
                    y = 0.5 * (y + root);
                } else {
                    derivative *= 0.5 * (1.0 - y / root);
                    y = 0.5 * (y - root);
                }
            }
            double next = x - (y - x) / (derivative - 1.0);
            if (Math.abs(next - x) <= 1.0e-15 * (1.0 + Math.abs(next))) {
                x = next;
                break;
            }
            x = next;
        }

        double y = x;
        double minimum = y;
        double maximum = y;
        for (int i = 1; i < length; ++i) {
            double root = Math.sqrt(y * y + 4.0);
            y = word[i] == 0 ? 0.5 * (y + root) : 0.5 * (y - root);
            minimum = Math.min(minimum, y);
            maximum = Math.max(maximum, y);
        }
        add(length * (maximum - minimum));
    }

    private static void generate(int position, int period) {
        if (position > length) {
            if (period == length) {
                handleNecklace();
            }
            return;
        }

        word[position] = word[position - period];
        generate(position + 1, period);
        if (word[position - period] == 0) {
            word[position] = 1;
            generate(position + 1, position);
        }
    }

    private static int mobius(int value) {
        int result = 1;
        for (int prime = 2; prime * prime <= value; prime += prime == 2 ? 1 : 2) {
            if (value % prime == 0) {
                value /= prime;
                if (value % prime == 0) {
                    return 0;
                }
                result = -result;
            }
        }
        return value > 1 ? -result : result;
    }

    private static long primitiveNecklaceCount(int n) {
        long count = 0;
        for (int divisor = 1; divisor <= n; ++divisor) {
            if (n % divisor == 0) {
                count += (long) mobius(divisor) * (1L << (n / divisor));
            }
        }
        return count / n;
    }

    private static double sumRanges(int maximumPeriod) {
        total = 0.0;
        compensation = 0.0;
        for (length = 2; length <= maximumPeriod; ++length) {
            word = new int[length + 1];
            generated = 0;
            generate(1, 1);
            assert generated == primitiveNecklaceCount(length);
        }
        return total;
    }

    public static void main(String[] args) {
        assert String.format(Locale.ROOT, "%.4f", sumRanges(2)).equals("2.8284");
        assert String.format(Locale.ROOT, "%.4f", sumRanges(3)).equals("14.6461");
        assert String.format(Locale.ROOT, "%.4f", sumRanges(5)).equals("124.1056");
        System.out.printf(Locale.ROOT, "%.4f%n", sumRanges(25));
    }
}
