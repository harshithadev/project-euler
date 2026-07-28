/*
Project Euler Problem 586: Binary Quadratic Form
https://projecteuler.net/problem=586

Answer: 82490213

Enumerates the possible exponent signatures of split primes (1 or 4 mod 5);
the remaining inert-prime square factors are counted by a prefix table.
*/

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class Problem0586 {
    private static int[] primesUpTo(int limit) {
        boolean[] composite = new boolean[limit + 1];
        int[] work = new int[limit];
        int count = 0;
        for (int value = 2; value <= limit; ++value) {
            if (!composite[value]) {
                work[count++] = value;
                if ((long) value * value <= limit) {
                    for (int multiple = value * value; multiple <= limit; multiple += value) {
                        composite[multiple] = true;
                    }
                }
            }
        }
        return Arrays.copyOf(work, count);
    }

    private static long power(long base, int exponent) {
        long result = 1;
        for (int index = 0; index < exponent; ++index) {
            result *= base;
        }
        return result;
    }

    private static boolean powerAtMost(long base, int exponent, long limit) {
        long result = 1;
        for (int index = 0; index < exponent; ++index) {
            if (result > limit / base) {
                return false;
            }
            result *= base;
        }
        return true;
    }

    private static long integerRoot(long value, int exponent) {
        if (exponent == 1) {
            return value;
        }
        long estimate = Math.max(1, (long) Math.pow(value, 1.0 / exponent));
        while (powerAtMost(estimate + 1, exponent, value)) {
            ++estimate;
        }
        while (!powerAtMost(estimate, exponent, value)) {
            --estimate;
        }
        return estimate;
    }

    private static void factorMultisets(
            int remaining, int minimum, List<Integer> current, List<int[]> output) {
        if (remaining == 1) {
            int[] factors = new int[current.size()];
            for (int index = 0; index < factors.length; ++index) {
                factors[index] = current.get(index);
            }
            output.add(factors);
            return;
        }
        for (int factor = minimum; factor <= remaining; ++factor) {
            if (remaining % factor == 0) {
                current.add(factor);
                factorMultisets(remaining / factor, factor, current, output);
                current.remove(current.size() - 1);
            }
        }
    }

    private static void permutations(
            int[] values, boolean[] used, int depth, int[] current, List<int[]> output) {
        if (depth == values.length) {
            output.add(current.clone());
            return;
        }
        int previous = -1;
        for (int index = 0; index < values.length; ++index) {
            if (!used[index] && values[index] != previous) {
                previous = values[index];
                used[index] = true;
                current[depth] = values[index];
                permutations(values, used, depth + 1, current, output);
                used[index] = false;
            }
        }
    }

    private static List<int[]> sequences(long n, int representations, int[] firstSplitPrimes) {
        List<int[]> result = new ArrayList<>();
        for (int divisorCount = 2 * representations;
                divisorCount <= 2 * representations + 1;
                ++divisorCount) {
            List<int[]> multisets = new ArrayList<>();
            factorMultisets(divisorCount, 2, new ArrayList<>(), multisets);
            for (int[] factors : multisets) {
                int[] exponents = new int[factors.length];
                for (int index = 0; index < factors.length; ++index) {
                    exponents[index] = factors[index] - 1;
                }
                Arrays.sort(exponents);
                List<int[]> ordered = new ArrayList<>();
                permutations(
                        exponents,
                        new boolean[exponents.length],
                        0,
                        new int[exponents.length],
                        ordered);
                for (int[] sequence : ordered) {
                    if (sequence.length > firstSplitPrimes.length) {
                        continue;
                    }
                    long product = 1;
                    boolean valid = true;
                    for (int index = 0; index < sequence.length; ++index) {
                        long primePower = power(firstSplitPrimes[index], sequence[index]);
                        if (product > n / primePower) {
                            valid = false;
                            break;
                        }
                        product *= primePower;
                    }
                    if (valid) {
                        result.add(sequence);
                    }
                }
            }
        }
        return result;
    }

    private static void generateMultipliers(
            int[] inertPrimes, int startIndex, long current, int maximum, boolean[] present) {
        for (long value = current; value <= maximum; value *= 5) {
            present[(int) value] = true;
            if (value > maximum / 5) {
                break;
            }
        }
        for (int index = startIndex; index < inertPrimes.length; ++index) {
            long square = (long) inertPrimes[index] * inertPrimes[index];
            if (current > maximum / square) {
                break;
            }
            for (long value = current * square; value <= maximum; value *= square) {
                generateMultipliers(inertPrimes, index + 1, value, maximum, present);
                if (value > maximum / square) {
                    break;
                }
            }
        }
    }

    private static int[] multiplierPrefix(int maximum) {
        int[] primes = primesUpTo((int) Math.sqrt(maximum) + 1);
        int[] inert = Arrays.stream(primes)
                .filter(prime -> prime % 5 == 2 || prime % 5 == 3)
                .toArray();
        boolean[] present = new boolean[maximum + 1];
        generateMultipliers(inert, 0, 1, maximum, present);
        int[] prefix = new int[maximum + 1];
        for (int value = 1; value <= maximum; ++value) {
            prefix[value] = prefix[value - 1] + (present[value] ? 1 : 0);
        }
        return prefix;
    }

    private static int upperBound(int[] values, long target, int from, int to) {
        int low = from;
        int high = to;
        while (low < high) {
            int middle = (low + high) >>> 1;
            if (values[middle] <= target) {
                low = middle + 1;
            } else {
                high = middle;
            }
        }
        return low;
    }

    private static final class SequenceCounter {
        private final long limit;
        private final int[] splitPrimes;
        private final int[] multiplierPrefix;
        private int[] sequence;
        private long total;

        SequenceCounter(long limit, int[] splitPrimes, int[] multiplierPrefix) {
            this.limit = limit;
            this.splitPrimes = splitPrimes;
            this.multiplierPrefix = multiplierPrefix;
        }

        private long sumLast(long core, int startIndex, int exponent) {
            long maximumPrime = integerRoot(limit / core, exponent);
            int end = upperBound(splitPrimes, maximumPrime, startIndex, splitPrimes.length);
            long result = 0;
            int index = startIndex;
            while (index < end) {
                long primePower = power(splitPrimes[index], exponent);
                long quotient = limit / (core * primePower);
                long highPrime = integerRoot(limit / (core * quotient), exponent);
                highPrime = Math.min(highPrime, maximumPrime);
                int next = upperBound(splitPrimes, highPrime, index, end);
                result += (long) (next - index) * multiplierPrefix[(int) quotient];
                index = next;
            }
            return result;
        }

        private void recurse(int position, int startIndex, long core) {
            if (position == sequence.length - 1) {
                total += sumLast(core, startIndex, sequence[position]);
                return;
            }
            int exponent = sequence[position];
            long maximumPrime = integerRoot(limit / core, exponent);
            for (int index = startIndex; index < splitPrimes.length; ++index) {
                if (index + sequence.length - 1 - position >= splitPrimes.length
                        || splitPrimes[index] > maximumPrime) {
                    break;
                }
                long nextCore = core * power(splitPrimes[index], exponent);
                long remaining = limit / nextCore;
                long minimumRemainder = 1;
                boolean valid = true;
                for (int nextPosition = position + 1;
                        nextPosition < sequence.length;
                        ++nextPosition) {
                    int primeIndex = index + nextPosition - position;
                    long factor = power(splitPrimes[primeIndex], sequence[nextPosition]);
                    if (minimumRemainder > remaining / factor) {
                        valid = false;
                        break;
                    }
                    minimumRemainder *= factor;
                }
                if (!valid) {
                    break;
                }
                recurse(position + 1, index + 1, nextCore);
            }
        }

        long count(int[] exponentSequence) {
            sequence = exponentSequence;
            total = 0;
            recurse(0, 0, 1);
            return total;
        }
    }

    private static long solve(long n, int representations) {
        int[] firstSplit = Arrays.stream(primesUpTo(20_000))
                .filter(prime -> prime % 5 == 1 || prime % 5 == 4)
                .toArray();
        List<int[]> sequences = sequences(n, representations, firstSplit);
        long minimumCore = Long.MAX_VALUE;
        int maximumNeededPrime = 0;
        for (int[] sequence : sequences) {
            long core = 1;
            for (int index = 0; index < sequence.length; ++index) {
                core *= power(firstSplit[index], sequence[index]);
            }
            minimumCore = Math.min(minimumCore, core);

            long prefix = 1;
            for (int index = 0; index + 1 < sequence.length; ++index) {
                prefix *= power(firstSplit[index], sequence[index]);
            }
            maximumNeededPrime = Math.max(
                    maximumNeededPrime,
                    (int) integerRoot(n / prefix, sequence[sequence.length - 1]));
        }
        int[] prefix = multiplierPrefix((int) (n / minimumCore));
        int[] splitPrimes = Arrays.stream(primesUpTo(maximumNeededPrime + 10))
                .filter(prime -> prime % 5 == 1 || prime % 5 == 4)
                .toArray();
        SequenceCounter counter = new SequenceCounter(n, splitPrimes, prefix);
        long answer = 0;
        for (int[] sequence : sequences) {
            answer += counter.count(sequence);
        }
        return answer;
    }

    public static void main(String[] args) {
        assert solve(100_000, 4) == 237;
        assert solve(100_000_000, 6) == 59_517;
        System.out.println(solve(1_000_000_000_000_000L, 40));
    }
}
