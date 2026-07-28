/*
Project Euler Problem 579: Lattice Points in Lattice Cubes
https://projecteuler.net/problem=579

Answer: 3805524

Primitive integer quaternions enumerate all lattice cube frames. Sign symmetry
is fixed canonically, and each frame is scaled and translated inside the box.
*/

import java.util.ArrayList;
import java.util.List;

public class Problem0579 {
    private static final long FRAME_MODULUS = 24_000_000_000L;

    private record Values(int[] values, int[] squares) {}

    private record ValueSets(Values even, Values odd, Values evenNonnegative, Values oddNonnegative) {}

    private record Pattern(Values a, Values b, Values c, Values d, int divisor, int normLimit) {}

    private record Task(Pattern pattern, int start, int end) {}

    private static int gcd(int first, int second) {
        first = Math.abs(first);
        second = Math.abs(second);
        while (second != 0) {
            int remainder = first % second;
            first = second;
            second = remainder;
        }
        return first;
    }

    private static Values values(List<Integer> source) {
        int[] entries = new int[source.size()];
        int[] squares = new int[source.size()];
        for (int index = 0; index < source.size(); ++index) {
            entries[index] = source.get(index);
            squares[index] = entries[index] * entries[index];
        }
        return new Values(entries, squares);
    }

    private static ValueSets buildValues(int maximum) {
        List<Integer> even = new ArrayList<>();
        List<Integer> odd = new ArrayList<>();
        List<Integer> evenNonnegative = new ArrayList<>();
        List<Integer> oddNonnegative = new ArrayList<>();
        for (int value = 0; value <= maximum; ++value) {
            if ((value & 1) == 0) {
                if (value == 0) {
                    even.add(0);
                    evenNonnegative.add(0);
                } else {
                    even.add(value);
                    even.add(-value);
                    evenNonnegative.add(value);
                }
            } else {
                odd.add(value);
                odd.add(-value);
                oddNonnegative.add(value);
            }
        }
        return new ValueSets(
                values(even), values(odd), values(evenNonnegative), values(oddNonnegative));
    }

    private static long multiplyMod(long first, long second) {
        first %= FRAME_MODULUS;
        second %= FRAME_MODULUS;
        long base = 1_000_000L;
        long high = first / base;
        long low = first % base;
        return ((high * second % FRAME_MODULUS) * base + low * second)
                % FRAME_MODULUS;
    }

    private static long taskSum(Task task) {
        Pattern pattern = task.pattern();
        Values aValues = pattern.a();
        Values bValues = pattern.b();
        Values cValues = pattern.c();
        Values dValues = pattern.d();
        int divisor = pattern.divisor();
        int maximumNorm = pattern.normLimit();
        int box = maximumNorm / divisor;
        long sum = 0;

        for (int ai = task.start(); ai < task.end(); ++ai) {
            int a = aValues.values()[ai];
            int aSquared = aValues.squares()[ai];
            boolean aZero = a == 0;
            for (int bi = 0; bi < bValues.values().length; ++bi) {
                int b = bValues.values()[bi];
                if (aZero && b < 0) {
                    continue;
                }
                int bSquared = bValues.squares()[bi];
                int firstSum = aSquared + bSquared;
                if (firstSum > maximumNorm) {
                    break;
                }
                int gcdAB = gcd(a, b);
                boolean abZero = aZero && b == 0;

                for (int ci = 0; ci < cValues.values().length; ++ci) {
                    int c = cValues.values()[ci];
                    if (abZero && c < 0) {
                        continue;
                    }
                    int cSquared = cValues.squares()[ci];
                    int secondSum = firstSum + cSquared;
                    if (secondSum > maximumNorm) {
                        break;
                    }
                    int gcdABC = gcd(gcdAB, c);
                    boolean abcZero = abZero && c == 0;

                    for (int di = 0; di < dValues.values().length; ++di) {
                        int d = dValues.values()[di];
                        if (abcZero && d <= 0) {
                            continue;
                        }
                        int norm = secondSum + dValues.squares()[di];
                        if (norm > maximumNorm) {
                            break;
                        }
                        if (norm == 0 || gcd(gcdABC, d) != 1) {
                            continue;
                        }

                        long u1 = (long) (aSquared + bSquared - cSquared - d * d) / divisor;
                        long u2 = 2L * (b * c - a * d) / divisor;
                        long u3 = 2L * (b * d + a * c) / divisor;
                        long v1 = 2L * (b * c + a * d) / divisor;
                        long v2 = (long) (aSquared - bSquared + cSquared - d * d) / divisor;
                        long v3 = 2L * (c * d - a * b) / divisor;
                        long w1 = 2L * (b * d - a * c) / divisor;
                        long w2 = 2L * (c * d + a * b) / divisor;
                        long w3 = (long) (aSquared - bSquared - cSquared + d * d) / divisor;

                        int spanX = (int) (Math.abs(u1) + Math.abs(v1) + Math.abs(w1));
                        int spanY = (int) (Math.abs(u2) + Math.abs(v2) + Math.abs(w2));
                        int spanZ = (int) (Math.abs(u3) + Math.abs(v3) + Math.abs(w3));
                        if (spanX > box || spanY > box || spanZ > box) {
                            continue;
                        }
                        int maximumSpan = Math.max(spanX, Math.max(spanY, spanZ));
                        int maximumScale = box / maximumSpan;

                        long edgeStep = norm / divisor;
                        int gcdU = gcd((int) u1, gcd((int) u2, (int) u3));
                        int gcdV = gcd((int) v1, gcd((int) v2, (int) v3));
                        int gcdW = gcd((int) w1, gcd((int) w2, (int) w3));
                        long gcdStep = (long) gcdU + gcdV + gcdW;
                        long placementsX = box + 1L - spanX;
                        long placementsY = box + 1L - spanY;
                        long placementsZ = box + 1L - spanZ;
                        long edge = edgeStep;
                        long gcdSum = gcdStep;

                        for (int scale = 1; scale <= maximumScale; ++scale) {
                            long placements = placementsX * placementsY * placementsZ;
                            long edgeSquared = multiplyMod(edge, edge);
                            long points = (multiplyMod(edgeSquared, edge)
                                            + multiplyMod(edge + 1, gcdSum)
                                            + 1)
                                    % FRAME_MODULUS;
                            sum = (sum + multiplyMod(placements, points)) % FRAME_MODULUS;
                            placementsX -= spanX;
                            placementsY -= spanY;
                            placementsZ -= spanZ;
                            edge += edgeStep;
                            gcdSum += gcdStep;
                        }
                    }
                }
            }
        }
        return sum;
    }

    private static long solve(int box) {
        ValueSets one = buildValues((int) Math.sqrt(box));
        ValueSets two = buildValues((int) Math.sqrt(2L * box));
        ValueSets four = buildValues((int) Math.sqrt(4L * box));
        List<Pattern> patterns = new ArrayList<>();
        for (int mask = 1; mask < 16; ++mask) {
            int oddCount = Integer.bitCount(mask);
            int divisor = oddCount == 2 ? 2 : oddCount == 4 ? 4 : 1;
            ValueSets set = divisor == 1 ? one : divisor == 2 ? two : four;
            patterns.add(new Pattern(
                    (mask & 1) != 0 ? set.oddNonnegative() : set.evenNonnegative(),
                    (mask & 2) != 0 ? set.odd() : set.even(),
                    (mask & 4) != 0 ? set.odd() : set.even(),
                    (mask & 8) != 0 ? set.odd() : set.even(),
                    divisor,
                    box * divisor));
        }

        List<Task> tasks = new ArrayList<>();
        for (Pattern pattern : patterns) {
            for (int start = 0; start < pattern.a().values().length; start += 4) {
                tasks.add(new Task(
                        pattern, start, Math.min(start + 4, pattern.a().values().length)));
            }
        }
        long frameSum = tasks.parallelStream()
                .mapToLong(Problem0579::taskSum)
                .reduce(0, (first, second) -> (first + second) % FRAME_MODULUS);
        assert frameSum % 24 == 0;
        return frameSum / 24;
    }

    public static void main(String[] args) {
        assert solve(1) == 8;
        assert solve(2) == 91;
        assert solve(4) == 1878;
        assert solve(5) == 5832;
        assert solve(10) == 387_003;
        System.out.println(solve(5000));
    }
}
