/*
Project Euler Problem 933: Paper Cutting
https://projecteuler.net/problem=933

Answer: 5707485980743099

Computes rectangle nimbers until each width reaches its provably constant tail.
The number of winning cuts is then linear in the height, so the long tail can
be summed arithmetically.
*/

import java.util.Arrays;

public class Problem0933 {
    private static final class WidthState {
        int threshold = 1;
        short tailGrundy;
        short[] prefix = {0};
    }

    private record SolveResult(long total, long[][] smallCounts) {}

    private static short valueAt(WidthState state, int height) {
        return height < state.threshold ? state.prefix[height] : state.tailGrundy;
    }

    private static SolveResult solve(int maximumWidth, int maximumHeight, boolean keepCounts) {
        WidthState[] states = new WidthState[maximumWidth + 1];
        for (int width = 0; width <= maximumWidth; ++width) {
            states[width] = new WidthState();
        }
        long[][] smallCounts =
                keepCounts ? new long[maximumWidth + 1][maximumHeight + 1] : null;
        long total = 0;

        for (int width = 2; width <= maximumWidth; ++width) {
            int rawBoundary = 1;
            for (int split = 1; split < width; ++split) {
                int threshold =
                        Math.max(states[split].threshold, states[width - split].threshold);
                rawBoundary = Math.max(rawBoundary, 2 * threshold + 1);
            }
            int limit = Math.min(maximumHeight, rawBoundary);

            short[][] verticalXor = new short[width][];
            for (int split = 1; split < width; ++split) {
                short[] values = new short[limit + 1];
                for (int height = 1; height <= limit; ++height) {
                    values[height] = (short) (valueAt(states[split], height)
                            ^ valueAt(states[width - split], height));
                }
                verticalXor[split] = values;
            }

            short[] grundy = new short[limit + 1];
            long[] winning = new long[limit + 1];
            int[] seen = new int[64];
            int stamp = 1;
            for (int height = 1; height <= limit; ++height) {
                ++stamp;
                long count = 0;
                int half = (height - 1) / 2;
                boolean even = (height & 1) == 0;
                for (int split = 1; split < width; ++split) {
                    short[] values = verticalXor[split];
                    for (int horizontal = 1; horizontal <= half; ++horizontal) {
                        int outcome = (values[horizontal] ^ values[height - horizontal])
                                & 0xffff;
                        if (outcome >= seen.length) {
                            seen = Arrays.copyOf(seen, outcome + 64);
                        }
                        seen[outcome] = stamp;
                        if (outcome == 0) {
                            count += 2;
                        }
                    }
                    if (even) {
                        seen[0] = stamp;
                        ++count;
                    }
                }
                int mex = 0;
                while (mex < seen.length && seen[mex] == stamp) {
                    ++mex;
                }
                grundy[height] = (short) mex;
                winning[height] = count;
                if (keepCounts) {
                    smallCounts[width][height] = count;
                }
            }

            if (rawBoundary <= maximumHeight) {
                int[] tailSeen = new int[64];
                tailSeen[0] = 1;
                long beta = 0;
                for (int split = 1; split < width; ++split) {
                    int threshold =
                            Math.max(states[split].threshold, states[width - split].threshold);
                    int constantXor =
                            states[split].tailGrundy ^ states[width - split].tailGrundy;
                    long zeros = 0;
                    for (int height = 1; height < threshold; ++height) {
                        int edge = (verticalXor[split][height] ^ constantXor) & 0xffff;
                        if (edge >= tailSeen.length) {
                            tailSeen = Arrays.copyOf(tailSeen, edge + 64);
                        }
                        tailSeen[edge] = 1;
                        if ((verticalXor[split][height] & 0xffff) == constantXor) {
                            ++zeros;
                        }
                    }
                    beta += -2L * threshold + 1 + 2 * zeros;
                }

                short infiniteGrundy = 0;
                while (infiniteGrundy < tailSeen.length && tailSeen[infiniteGrundy] == 1) {
                    ++infiniteGrundy;
                }
                assert grundy[limit] == infiniteGrundy;
                assert winning[limit] == (long) (width - 1) * rawBoundary + beta;

                int threshold = limit;
                while (threshold >= 1 && grundy[threshold] == infiniteGrundy) {
                    --threshold;
                }
                ++threshold;
                states[width].threshold = threshold;
                states[width].tailGrundy = infiniteGrundy;
                states[width].prefix = Arrays.copyOf(grundy, threshold);

                for (int height = 2; height < rawBoundary; ++height) {
                    total += winning[height];
                }
                long count = maximumHeight - (long) rawBoundary + 1;
                long heightSum =
                        (rawBoundary + (long) maximumHeight) * count / 2;
                total += (width - 1L) * heightSum + beta * count;
            } else {
                states[width].threshold = maximumHeight + 1;
                states[width].tailGrundy = 0;
                states[width].prefix = grundy;
                for (int height = 2; height <= maximumHeight; ++height) {
                    total += winning[height];
                }
            }
        }
        return new SolveResult(total, smallCounts);
    }

    public static void main(String[] args) {
        SolveResult checkpoint = solve(12, 123, true);
        assert checkpoint.smallCounts()[5][3] == 4;
        assert checkpoint.total() == 327_398;
        System.out.println(solve(123, 1_234_567, false).total());
    }
}
