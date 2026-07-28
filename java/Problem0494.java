/*
Project Euler Problem 494: Collatz Prefix Families
https://projecteuler.net/problem=494

Answer: 2880067194446832666

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/494/
*/

import java.math.BigInteger;
import java.util.*;

public class Problem0494 {
    private record Source(int steps, BigInteger value) {}

    static long fib(int n) {
        if (n <= 0)
            return 0;
        if (n <= 2)
            return 1;
        long a = 1;
        long b = 1;
        for (int i = 2; i < n; i++) {
            long c = a + b;
            a = b;
            b = c;
        }
        return b;
    }

    static int collLength(long n) {
        int len = 0;
        while ((n & (n - 1)) != 0) {
            len++;
            if ((n & 1) != 0)
                n = 3 * n + 1;
            else
                n >>= 1;
        }
        return len;
    }

    static long countBack(List<Source> sources) {
        List<Source> pending = new ArrayList<>();
        for (Source source : sources) {
            if (source.steps() < 0)
                continue;
            int adjusted = source.value().mod(BigInteger.valueOf(3)).signum() == 0
                    ? 0 : source.steps();
            pending.add(new Source(adjusted, source.value()));
        }
        if (pending.isEmpty())
            return 0;

        pending.sort(Comparator
                .comparingInt(Source::steps)
                .reversed()
                .thenComparing(Source::value, Comparator.reverseOrder()));
        int precomputeLength = Math.max(0, (pending.get(0).steps() - 2) / 3);
        int maxOnes = (precomputeLength + 1) / 2;
        long[] pow3 = new long[maxOnes + 3];
        pow3[0] = 1;
        for (int i = 1; i < pow3.length; i++)
            pow3[i] = pow3[i - 1] * 3;

        List<long[]> counts = new ArrayList<>();
        counts.add(new long[] {1, 1});
        long answer = 0;

        for (int length = 1; length <= precomputeLength; length++) {
            while (!pending.isEmpty()
                    && pending.get(pending.size() - 1).steps() == length - 1) {
                BigInteger value = pending.remove(pending.size() - 1).value();
                for (int ones = 0; ones < counts.size(); ones++) {
                    long modulus = 2 * pow3[ones];
                    int index = value.mod(BigInteger.valueOf(modulus)).intValue();
                    answer += counts.get(ones)[index];
                }
            }

            if ((length & 1) != 0) {
                int ones = (length + 1) / 2;
                long[] layer = new long[Math.toIntExact(2 * pow3[ones])];
                layer[Math.toIntExact((pow3[ones] - 1) << 1)] = 1;
                counts.add(layer);
            }

            for (int ones = length / 2; ones >= 1; ones--) {
                long power = pow3[ones];
                int size = Math.toIntExact(2 * power);
                long[] next = new long[size];
                long[] current = counts.get(ones);
                for (int i = 0; i < size; i += 2) {
                    long count = current[i];
                    if (count == 0)
                        continue;
                    int half = i >> 1;
                    next[half] += count;
                    next[Math.toIntExact(half + power)] += count;
                }

                long[] previous = counts.get(ones - 1);
                for (int i = 1; i < previous.length; i += 2) {
                    long count = previous[i];
                    if (count != 0)
                        next[3 * i + 1] += count;
                }
                counts.set(ones, next);
            }
        }

        int[] count4 = {
            1, 2, 3, 1, 4, 3, 1, 2, 4,
            1, 3, 3, 1, 2, 3, 1, 4, 4
        };
        int mod4Target = precomputeLength % 4;
        for (Source source : pending) {
            int steps = source.steps();
            List<BigInteger> states = new ArrayList<>();
            states.add(source.value());

            while (steps % 4 != mod4Target) {
                List<BigInteger> next = new ArrayList<>(states.size() * 2);
                for (BigInteger value : states) {
                    next.add(value.shiftLeft(1));
                    if (value.mod(BigInteger.valueOf(6)).intValue() == 4)
                        next.add(value.divide(BigInteger.valueOf(3)));
                }
                states = next;
                steps--;
            }

            while (steps != precomputeLength) {
                List<BigInteger> next = new ArrayList<>(states.size() * 4);
                for (BigInteger value : states) {
                    if (value.mod(BigInteger.valueOf(3)).signum() == 0) {
                        next.add(BigInteger.ZERO);
                        continue;
                    }
                    int branches = count4[value.mod(BigInteger.valueOf(18)).intValue()];
                    if (branches >= 1)
                        next.add(value.shiftLeft(4));
                    if (branches >= 2) {
                        BigInteger transformed =
                                value.shiftLeft(3).divide(BigInteger.valueOf(3));
                        next.add(transformed);
                        if (branches >= 3) {
                            next.add(transformed.add(
                                    value.mod(BigInteger.valueOf(3)))
                                    .subtract(BigInteger.valueOf(3)));
                        }
                        if (branches >= 4) {
                            next.add(value.subtract(BigInteger.ONE)
                                    .shiftLeft(2)
                                    .divide(BigInteger.valueOf(9)));
                        }
                    }
                }
                states = next;
                steps -= 4;
            }

            for (BigInteger value : states) {
                for (int ones = 0; ones < counts.size(); ones++) {
                    long modulus = 2 * pow3[ones];
                    int index = value.mod(BigInteger.valueOf(modulus)).intValue();
                    answer += counts.get(ones)[index];
                }
            }
        }
        return answer;
    }

    static long solveF(int steps) {
        int[] seeds = { 9, 19, 37, 51, 155, 159 };
        List<Source> sources = new ArrayList<>();
        for (int seed : seeds)
            sources.add(new Source(
                    steps - collLength(seed),
                    BigInteger.valueOf(seed)));
        return fib(steps) + countBack(sources);
    }

    public static void main(String[] args) {
        assert solveF(5) == 5;
        assert solveF(10) == 55;
        assert solveF(20) == 6771;
        System.out.println(solveF(90));
    }
}
