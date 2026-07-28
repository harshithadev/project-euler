/*
Project Euler Problem 714: Duodigits
https://projecteuler.net/problem=714

Answer: 2.452767775565e20

Enumerates the ordered duodigits of at most 15 digits for moduli coprime to 10.
Multiples of 10 are reduced to the smallest {0,1}-multiple of a smaller modulus.
*/

import java.math.BigInteger;
import java.util.ArrayDeque;
import java.util.Arrays;

public class Problem0714 {
    private static final class LongValues {
        private long[] values = new long[2_000_000];
        private int size;

        void add(long value) {
            if (size == values.length) {
                values = Arrays.copyOf(values, values.length * 2);
            }
            values[size++] = value;
        }

        long[] finish() {
            return Arrays.copyOf(values, size);
        }
    }

    private static boolean isDuodigit(int value) {
        boolean[] digits = new boolean[10];
        int count = 0;
        while (value > 0) {
            int digit = value % 10;
            if (!digits[digit]) {
                digits[digit] = true;
                if (++count > 2) {
                    return false;
                }
            }
            value /= 10;
        }
        return true;
    }

    private static long[] candidates() {
        LongValues output = new LongValues();
        for (int length = 1; length <= 15; ++length) {
            long repunit = 0;
            for (int index = 0; index < length; ++index) {
                repunit = repunit * 10 + 1;
            }
            for (int digit = 1; digit <= 9; ++digit) {
                output.add(digit * repunit);
            }

            int limit = 1 << length;
            int leadingBit = 1 << (length - 1);
            for (int lowDigit = 0; lowDigit <= 8; ++lowDigit) {
                for (int highDigit = lowDigit + 1; highDigit <= 9; ++highDigit) {
                    int firstMask = lowDigit == 0 ? leadingBit : 1;
                    int lastMask = limit - 1;
                    for (int mask = firstMask; mask < lastMask; ++mask) {
                        if (lowDigit == 0 && (mask & leadingBit) == 0) {
                            continue;
                        }
                        long number = 0;
                        for (int position = length - 1; position >= 0; --position) {
                            number = number * 10
                                    + (((mask >>> position) & 1) != 0
                                            ? highDigit
                                            : lowDigit);
                        }
                        output.add(number);
                    }
                }
            }
        }
        long[] result = output.finish();
        Arrays.sort(result);
        return result;
    }

    private static String smallestZeroOneMultiple(int modulus) {
        if (modulus == 1) {
            return "1";
        }
        int[] previous = new int[modulus];
        byte[] digit = new byte[modulus];
        Arrays.fill(previous, -1);
        int start = 1 % modulus;
        ArrayDeque<Integer> queue = new ArrayDeque<>();
        queue.add(start);
        previous[start] = -2;
        digit[start] = 1;
        while (previous[0] == -1) {
            int remainder = queue.removeFirst();
            int timesTen = remainder * 10 % modulus;
            for (int nextDigit = 0; nextDigit <= 1; ++nextDigit) {
                int next = (timesTen + nextDigit) % modulus;
                if (previous[next] == -1) {
                    previous[next] = remainder;
                    digit[next] = (byte) nextDigit;
                    queue.addLast(next);
                }
            }
        }
        StringBuilder reversed = new StringBuilder();
        for (int remainder = 0; ; remainder = previous[remainder]) {
            reversed.append((char) ('0' + digit[remainder]));
            if (previous[remainder] == -2) {
                return reversed.reverse().toString();
            }
        }
    }

    private static int gcd(int first, int second) {
        while (second != 0) {
            int remainder = first % second;
            first = second;
            second = remainder;
        }
        return first;
    }

    private static String bestZeroDigitMultiple(int modulus, String[] zeroOne) {
        String best = null;
        for (int digit = 1; digit <= 9; ++digit) {
            String pattern = zeroOne[modulus / gcd(modulus, digit)];
            String candidate = pattern.replace('1', (char) ('0' + digit));
            if (best == null
                    || candidate.length() < best.length()
                    || candidate.length() == best.length() && candidate.compareTo(best) < 0) {
                best = candidate;
            }
        }
        return best;
    }

    private static BigInteger sum(int limit) {
        long[] candidates = candidates();
        String[] zeroOne = new String[5001];
        for (int modulus = 1; modulus <= 5000; ++modulus) {
            zeroOne[modulus] = smallestZeroOneMultiple(modulus);
        }

        BigInteger[] values = new BigInteger[limit + 1];
        BigInteger total = BigInteger.ZERO;
        for (int n = 1; n <= limit; ++n) {
            BigInteger value;
            if (n % 10 == 0) {
                value = new BigInteger(bestZeroDigitMultiple(n / 10, zeroOne) + "0");
            } else if (isDuodigit(n)) {
                value = BigInteger.valueOf(n);
            } else {
                long found = 0;
                for (long candidate : candidates) {
                    if (candidate % n == 0) {
                        found = candidate;
                        break;
                    }
                }
                if (found == 0) {
                    throw new IllegalStateException("No 15-digit duodigit multiple for " + n);
                }
                value = BigInteger.valueOf(found);
            }
            values[n] = value;
            total = total.add(value);
            if (n == 110) {
                assert total.equals(BigInteger.valueOf(11_047));
            } else if (n == 150) {
                assert total.equals(BigInteger.valueOf(53_312));
            } else if (n == 500) {
                assert total.equals(BigInteger.valueOf(29_570_988));
            }
        }
        assert values[12].equals(BigInteger.valueOf(12));
        assert values[102].equals(BigInteger.valueOf(1122));
        assert values[103].equals(BigInteger.valueOf(515));
        assert values[290].equals(BigInteger.valueOf(11_011_010));
        assert values[317].equals(BigInteger.valueOf(211_122));
        return total;
    }

    private static String scientific(BigInteger value) {
        String digits = value.toString();
        int exponent = digits.length() - 1;
        String significant = digits.substring(0, 13);
        if (digits.length() > 13 && digits.charAt(13) >= '5') {
            BigInteger rounded = new BigInteger(significant).add(BigInteger.ONE);
            significant = rounded.toString();
            if (significant.length() > 13) {
                significant = significant.substring(0, 13);
                ++exponent;
            }
        }
        return significant.charAt(0) + "." + significant.substring(1) + "e" + exponent;
    }

    public static void main(String[] args) {
        System.out.println(scientific(sum(50_000)));
    }
}
