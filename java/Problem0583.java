/*
Project Euler Problem 583: Heron Envelopes
https://projecteuler.net/problem=583

Answer: 1174137929000
*/

import java.util.Arrays;

public final class Problem0583 {
    private Problem0583() {
    }

    private static TriangleData buildTriangles(int limit) {
        int[] counts = new int[limit + 1];
        int maximumM = (int) Math.sqrt(limit) + 2;
        for (int m = 2; m <= maximumM; m++) {
            for (int n = 1; n < m; n++) {
                if (((m - n) & 1) == 0 || gcd(m, n) != 1) {
                    continue;
                }
                int firstLeg = m * m - n * n;
                int secondLeg = 2 * m * n;
                int hypotenuse = m * m + n * n;
                if (hypotenuse > limit) {
                    continue;
                }
                int maximumScale = limit / hypotenuse;
                for (int scale = 1; scale <= maximumScale; scale++) {
                    counts[scale * firstLeg]++;
                    counts[scale * secondLeg]++;
                }
            }
        }

        int[] offsets = prefixOffsets(counts);
        long[] values = new long[offsets[limit + 1]];
        int[] cursor = offsets.clone();
        for (int m = 2; m <= maximumM; m++) {
            for (int n = 1; n < m; n++) {
                if (((m - n) & 1) == 0 || gcd(m, n) != 1) {
                    continue;
                }
                int firstLeg = m * m - n * n;
                int secondLeg = 2 * m * n;
                int hypotenuse = m * m + n * n;
                if (hypotenuse > limit) {
                    continue;
                }
                int maximumScale = limit / hypotenuse;
                for (int scale = 1; scale <= maximumScale; scale++) {
                    int first = scale * firstLeg;
                    int second = scale * secondLeg;
                    int side = scale * hypotenuse;
                    values[cursor[first]++] = pack(second, side);
                    values[cursor[second]++] = pack(first, side);
                }
            }
        }
        return new TriangleData(offsets, values);
    }

    private static RectangleData buildRectangles(int limit) {
        int[] counts = new int[limit + 1];
        int maximumLeg = 2 * limit;
        int maximumM = (int) Math.sqrt(maximumLeg) + 2;
        for (int m = 2; m <= maximumM; m++) {
            for (int n = 1; n < m; n++) {
                if (((m - n) & 1) == 0 || gcd(m, n) != 1) {
                    continue;
                }
                int firstLeg = m * m - n * n;
                int secondLeg = 2 * m * n;
                int largest = Math.max(firstLeg, secondLeg);
                if (largest > maximumLeg) {
                    continue;
                }
                int maximumScale = maximumLeg / largest;
                for (int scale = 1; scale <= maximumScale; scale++) {
                    int first = scale * firstLeg;
                    int second = scale * secondLeg;
                    if ((first & 1) == 0) {
                        int a = first / 2;
                        if (a <= limit && second <= limit) {
                            counts[a]++;
                        }
                    }
                    if ((second & 1) == 0) {
                        int a = second / 2;
                        if (a <= limit && first <= limit) {
                            counts[a]++;
                        }
                    }
                }
            }
        }

        int[] offsets = prefixOffsets(counts);
        int[] values = new int[offsets[limit + 1]];
        int[] cursor = offsets.clone();
        for (int m = 2; m <= maximumM; m++) {
            for (int n = 1; n < m; n++) {
                if (((m - n) & 1) == 0 || gcd(m, n) != 1) {
                    continue;
                }
                int firstLeg = m * m - n * n;
                int secondLeg = 2 * m * n;
                int largest = Math.max(firstLeg, secondLeg);
                if (largest > maximumLeg) {
                    continue;
                }
                int maximumScale = maximumLeg / largest;
                for (int scale = 1; scale <= maximumScale; scale++) {
                    int first = scale * firstLeg;
                    int second = scale * secondLeg;
                    if ((first & 1) == 0) {
                        int a = first / 2;
                        if (a <= limit && second <= limit) {
                            values[cursor[a]++] = second;
                        }
                    }
                    if ((second & 1) == 0) {
                        int a = second / 2;
                        if (a <= limit && first <= limit) {
                            values[cursor[a]++] = first;
                        }
                    }
                }
            }
        }
        return new RectangleData(offsets, values);
    }

    private static int[] prefixOffsets(int[] counts) {
        int[] offsets = new int[counts.length + 1];
        for (int value = 1; value < counts.length; value++) {
            offsets[value + 1] = offsets[value] + counts[value];
        }
        return offsets;
    }

    private static long solve(int perimeterLimit) {
        int limit = perimeterLimit / 2;
        TriangleData triangles = buildTriangles(limit);
        RectangleData rectangles = buildRectangles(limit);

        for (int a = 1; a <= limit; a++) {
            Arrays.sort(triangles.values(),
                    triangles.offsets()[a], triangles.offsets()[a + 1]);
            Arrays.sort(rectangles.values(),
                    rectangles.offsets()[a], rectangles.offsets()[a + 1]);
        }

        int[] marks = new int[limit + 1];
        int stamp = 0;
        long total = 0;
        for (int a = 1; a <= limit; a++) {
            int triangleBegin = triangles.offsets()[a];
            int triangleEnd = triangles.offsets()[a + 1];
            int rectangleBegin = rectangles.offsets()[a];
            int rectangleEnd = rectangles.offsets()[a + 1];
            if (triangleBegin == triangleEnd || rectangleBegin == rectangleEnd) {
                continue;
            }

            stamp++;
            for (int index = triangleBegin; index < triangleEnd; index++) {
                int leg = unpackFirst(triangles.values()[index]);
                marks[leg] = stamp;
            }

            for (int index = rectangleBegin; index < rectangleEnd; index++) {
                int height = rectangles.values()[index];
                int sideLimit = limit - a - height;
                if (sideLimit <= 0) {
                    break;
                }
                for (int triangle = triangleBegin;
                     triangle < triangleEnd; triangle++) {
                    long packed = triangles.values()[triangle];
                    int leg = unpackFirst(packed);
                    if (leg >= height) {
                        break;
                    }
                    int side = unpackSecond(packed);
                    if (side > sideLimit) {
                        break;
                    }
                    int combinedLeg = height + leg;
                    if (marks[combinedLeg] == stamp) {
                        total += 2L * (a + height + side);
                    }
                }
            }
        }
        return total;
    }

    private static long pack(int first, int second) {
        return (long) first << 32 | second & 0xffff_ffffL;
    }

    private static int unpackFirst(long value) {
        return (int) (value >>> 32);
    }

    private static int unpackSecond(long value) {
        return (int) value;
    }

    private static int gcd(int left, int right) {
        while (right != 0) {
            int remainder = left % right;
            left = right;
            right = remainder;
        }
        return left;
    }

    public static void main(String[] args) {
        System.out.println(solve(10_000_000));
    }

    private record TriangleData(int[] offsets, long[] values) {
    }

    private record RectangleData(int[] offsets, int[] values) {
    }
}
