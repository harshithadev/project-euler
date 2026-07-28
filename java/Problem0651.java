/*
Project Euler Problem 651: Patterned Cylinders
https://projecteuler.net/problem=651

Answer: 448233151

Burnside's lemma over D_a x D_b, with surjection counts enforcing that every
labelled colour occurs.
*/

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class Problem0651 {
    private static final long MODULUS = 1_000_000_007L;

    private record CycleType(Map<Integer, Integer> cycles, int multiplicity) {}

    private static long modPow(long base, long exponent) {
        long result = 1;
        while (exponent > 0) {
            if ((exponent & 1L) != 0) {
                result = result * base % MODULUS;
            }
            base = base * base % MODULUS;
            exponent >>= 1;
        }
        return result;
    }

    private static int gcd(int first, int second) {
        while (second != 0) {
            int remainder = first % second;
            first = second;
            second = remainder;
        }
        return first;
    }

    private static Map<Integer, Integer> factorize(int value) {
        Map<Integer, Integer> factors = new HashMap<>();
        for (int prime = 2; (long) prime * prime <= value; prime += prime == 2 ? 1 : 2) {
            while (value % prime == 0) {
                factors.merge(prime, 1, Integer::sum);
                value /= prime;
            }
        }
        if (value > 1) {
            factors.put(value, 1);
        }
        return factors;
    }

    private static List<int[]> divisorsAndTotients(Map<Integer, Integer> factors) {
        List<int[]> result = new ArrayList<>();
        result.add(new int[] {1, 1});
        for (Map.Entry<Integer, Integer> factor : factors.entrySet()) {
            List<int[]> next = new ArrayList<>();
            int power = 1;
            for (int exponent = 0; exponent <= factor.getValue(); ++exponent) {
                int totient = exponent == 0 ? 1 : power / factor.getKey() * (factor.getKey() - 1);
                for (int[] existing : result) {
                    next.add(new int[] {existing[0] * power, existing[1] * totient});
                }
                power *= factor.getKey();
            }
            result = next;
        }
        return result;
    }

    private static List<CycleType> dihedralTypes(int n) {
        List<CycleType> result = new ArrayList<>();
        for (int[] divisor : divisorsAndTotients(factorize(n))) {
            result.add(new CycleType(Map.of(divisor[0], n / divisor[0]), divisor[1]));
        }
        if ((n & 1) != 0) {
            result.add(new CycleType(Map.of(1, 1, 2, (n - 1) / 2), n));
        } else {
            result.add(new CycleType(Map.of(1, 2, 2, (n - 2) / 2), n / 2));
            result.add(new CycleType(Map.of(2, n / 2), n / 2));
        }
        return result;
    }

    private static long cyclesOnGrid(CycleType first, CycleType second) {
        long result = 0;
        for (Map.Entry<Integer, Integer> a : first.cycles().entrySet()) {
            for (Map.Entry<Integer, Integer> b : second.cycles().entrySet()) {
                result += (long) a.getValue()
                        * b.getValue()
                        * gcd(a.getKey(), b.getKey());
            }
        }
        return result;
    }

    private static long[] combinations(int n) {
        long[] result = new long[n + 1];
        result[0] = 1;
        for (int k = 1; k <= n; ++k) {
            result[k] = result[k - 1] * (n - k + 1) / k;
        }
        return result;
    }

    private static long surjections(long cycles, int colours, long[] combinations) {
        long result = 0;
        for (int excluded = 0; excluded <= colours; ++excluded) {
            long term = combinations[excluded] % MODULUS
                    * modPow(colours - excluded, cycles) % MODULUS;
            result += (excluded & 1) == 0 ? term : MODULUS - term;
            result %= MODULUS;
        }
        return result;
    }

    private static long count(int colours, int rows, int columns) {
        List<CycleType> rowTypes = dihedralTypes(rows);
        List<CycleType> columnTypes = dihedralTypes(columns);
        Map<Long, Long> weights = new HashMap<>();
        for (CycleType row : rowTypes) {
            for (CycleType column : columnTypes) {
                long cycles = cyclesOnGrid(row, column);
                long weight = (long) row.multiplicity() * column.multiplicity() % MODULUS;
                weights.merge(cycles, weight, (first, second) -> (first + second) % MODULUS);
            }
        }

        long[] binomial = combinations(colours);
        long numerator = 0;
        for (Map.Entry<Long, Long> entry : weights.entrySet()) {
            numerator = (numerator
                            + entry.getValue()
                                    * surjections(entry.getKey(), colours, binomial))
                    % MODULUS;
        }
        long denominator = 4L * rows % MODULUS * columns % MODULUS;
        return numerator * modPow(denominator, MODULUS - 2) % MODULUS;
    }

    public static void main(String[] args) {
        assert count(2, 2, 3) == 11;
        assert count(3, 2, 3) == 56;
        assert count(2, 3, 4) == 156;
        assert count(8, 13, 21) == 49_718_354;
        assert count(13, 144, 233) == 907_081_451;

        int[] fibonacci = new int[41];
        fibonacci[1] = 1;
        for (int index = 2; index <= 40; ++index) {
            fibonacci[index] = fibonacci[index - 1] + fibonacci[index - 2];
        }
        long answer = 0;
        for (int index = 4; index <= 40; ++index) {
            answer = (answer + count(index, fibonacci[index - 1], fibonacci[index]))
                    % MODULUS;
        }
        System.out.println(answer);
    }
}
