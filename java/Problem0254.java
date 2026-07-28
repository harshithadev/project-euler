/*
Project Euler Problem 254: Sums of Digit Factorials
https://projecteuler.net/problem=254

Answer: 8184523820510
*/

import java.util.ArrayList;
import java.util.List;

public final class Problem0254 {
    private static final int[] FACTORIALS = new int[10];
    private static final int NINE_FACTORIAL = 362_880;
    private static final int PACKED_MASK = (1 << 19) - 1;

    private Problem0254() {
    }

    private static long smallestNumberWithDigitSum(int total) {
        int nines = total / 9;
        int leading = total % 9;
        long result = leading;
        for (int index = 0; index < nines; index++) {
            result = result * 10 + 9;
        }
        return result;
    }

    private static byte[] lowDigitSums(int limit) {
        byte[] sums = new byte[limit + 1];
        for (int number = 1; number <= limit; number++) {
            sums[number] = (byte) (Byte.toUnsignedInt(sums[number / 10])
                    + number % 10);
        }
        return sums;
    }

    private static RemainderData factoradicRemainders() {
        byte[][] counts = new byte[9][NINE_FACTORIAL];
        byte[] lengths = new byte[NINE_FACTORIAL];
        byte[] digitSums = new byte[NINE_FACTORIAL];
        List<List<Long>> packedBuckets = new ArrayList<>(9);
        for (int residue = 0; residue < 9; residue++) {
            packedBuckets.add(new ArrayList<>());
        }

        for (int remainder = 0; remainder < NINE_FACTORIAL; remainder++) {
            int value = remainder;
            int length = 0;
            int digitSum = 0;
            for (int digit = 8; digit >= 1; digit--) {
                int count = value / FACTORIALS[digit];
                value %= FACTORIALS[digit];
                counts[digit][remainder] = (byte) count;
                length += count;
                digitSum += digit * count;
            }
            lengths[remainder] = (byte) length;
            digitSums[remainder] = (byte) digitSum;

            long code = length;
            for (int digit = 1; digit <= 8; digit++) {
                code = code * 9 + 8 - Byte.toUnsignedInt(counts[digit][remainder]);
            }
            packedBuckets.get(remainder % 9).add((code << 19) | remainder);
        }

        int[][] buckets = new int[9][];
        for (int residue = 0; residue < 9; residue++) {
            List<Long> packed = packedBuckets.get(residue);
            packed.sort(null);
            buckets[residue] = new int[packed.size()];
            for (int index = 0; index < packed.size(); index++) {
                buckets[residue][index] = (int) (packed.get(index) & PACKED_MASK);
            }
        }
        return new RemainderData(buckets, counts, lengths, digitSums);
    }

    private static boolean isBetter(long nines, int remainder,
                                    long bestNines, int bestRemainder,
                                    RemainderData data) {
        if (bestRemainder < 0) {
            return true;
        }
        long length = nines + Byte.toUnsignedInt(data.lengths()[remainder]);
        long bestLength = bestNines
                + Byte.toUnsignedInt(data.lengths()[bestRemainder]);
        if (length != bestLength) {
            return length < bestLength;
        }
        for (int digit = 1; digit <= 8; digit++) {
            int count = Byte.toUnsignedInt(data.counts()[digit][remainder]);
            int bestCount = Byte.toUnsignedInt(
                    data.counts()[digit][bestRemainder]);
            if (count != bestCount) {
                return count > bestCount;
            }
        }
        return nines > bestNines;
    }

    private static long solve(int limit) {
        byte[] decimalSums = lowDigitSums(1_000_000 + NINE_FACTORIAL - 1);
        RemainderData data = factoradicRemainders();
        long total = 0;

        for (int target = 1; target <= limit; target++) {
            long minimumK = smallestNumberWithDigitSum(target);
            long minimumNines = minimumK / NINE_FACTORIAL;
            long bestNines = -1;
            int bestRemainder = -1;

            for (int extraNines = 0; extraNines < 37; extraNines++) {
                long nines = minimumNines + extraNines;
                if (bestRemainder >= 0
                        && nines >= bestNines
                        + Byte.toUnsignedInt(data.lengths()[bestRemainder])) {
                    break;
                }

                long base = nines * NINE_FACTORIAL;
                long high = base / 1_000_000;
                int low = (int) (base % 1_000_000);
                int neededWithoutCarry = target - digitSum(high);
                int neededWithCarry = target - digitSum(high + 1);
                if (neededWithoutCarry < 0 || neededWithoutCarry > 54) {
                    neededWithoutCarry = -1;
                }
                if (neededWithCarry < 0 || neededWithCarry > 54) {
                    neededWithCarry = -1;
                }

                int chosenRemainder = -1;
                for (int remainder : data.buckets()[target % 9]) {
                    int lowPart = low + remainder;
                    if (lowPart < 1_000_000) {
                        if (Byte.toUnsignedInt(decimalSums[lowPart])
                                == neededWithoutCarry) {
                            chosenRemainder = remainder;
                            break;
                        }
                    } else if (Byte.toUnsignedInt(
                            decimalSums[lowPart - 1_000_000]) == neededWithCarry) {
                        chosenRemainder = remainder;
                        break;
                    }
                }

                if (chosenRemainder >= 0
                        && isBetter(nines, chosenRemainder,
                        bestNines, bestRemainder, data)) {
                    bestNines = nines;
                    bestRemainder = chosenRemainder;
                }
            }

            if (bestRemainder < 0) {
                throw new AssertionError("No candidate for g(" + target + ')');
            }
            total += Byte.toUnsignedInt(data.digitSums()[bestRemainder])
                    + 9 * bestNines;
        }
        return total;
    }

    private static int digitSum(long number) {
        int total = 0;
        while (number != 0) {
            total += (int) (number % 10);
            number /= 10;
        }
        return total;
    }

    public static void main(String[] args) {
        FACTORIALS[0] = 1;
        for (int digit = 1; digit <= 9; digit++) {
            FACTORIALS[digit] = digit * FACTORIALS[digit - 1];
        }
        System.out.println(solve(150));
    }

    private record RemainderData(int[][] buckets, byte[][] counts,
                                 byte[] lengths, byte[] digitSums) {
    }
}
