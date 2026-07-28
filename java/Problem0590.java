/*
Project Euler Problem 590: Sets with a Given Least Common Multiple
https://projecteuler.net/problem=590

Answer: 834171904

Groups primes by their exponent in lcm(1,...,50000), evaluates the
inclusion-exclusion sum modulo 5^9, and combines it with the zero residue mod 2^9.
*/

import java.math.BigInteger;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

public class Problem0590 {
    private static final long MODULUS = 1_000_000_000L;
    private static final long MOD_TWO = 512;
    private static final long MOD_FIVE = 1_953_125;
    private static final long PHI_FIVE = 1_562_500;

    private record Term(long multiplier, long weight) {}

    private static List<Integer> primesUpTo(int limit) {
        boolean[] composite = new boolean[limit + 1];
        List<Integer> primes = new ArrayList<>();
        for (int value = 2; value <= limit; ++value) {
            if (!composite[value]) {
                primes.add(value);
                if ((long) value * value <= limit) {
                    for (int multiple = value * value; multiple <= limit; multiple += value) {
                        composite[multiple] = true;
                    }
                }
            }
        }
        return primes;
    }

    private static int maximumExponent(int prime, int limit) {
        int exponent = 1;
        long power = prime;
        while (power * prime <= limit) {
            power *= prime;
            ++exponent;
        }
        return exponent;
    }

    private static long modPow(long base, long exponent, long modulus) {
        long result = 1;
        base %= modulus;
        while (exponent > 0) {
            if ((exponent & 1L) != 0) {
                result = result * base % modulus;
            }
            base = base * base % modulus;
            exponent >>= 1;
        }
        return result;
    }

    private static List<Long> signedBinomialCoefficients(int n) {
        List<Long> result = new ArrayList<>(n + 1);
        BigInteger coefficient = BigInteger.ONE;
        BigInteger modulus = BigInteger.valueOf(MOD_FIVE);
        for (int k = 0; k <= n; ++k) {
            long residue = coefficient.mod(modulus).longValueExact();
            result.add(((n - k) & 1) == 0 ? residue : (MOD_FIVE - residue) % MOD_FIVE);
            if (k != n) {
                coefficient = coefficient
                        .multiply(BigInteger.valueOf(n - k))
                        .divide(BigInteger.valueOf(k + 1L));
            }
        }
        return result;
    }

    private static List<Term> groupTerms(int exponent, int count) {
        List<Term> result = new ArrayList<>(count + 1);
        BigInteger coefficient = BigInteger.ONE;
        BigInteger modulus = BigInteger.valueOf(MOD_FIVE);
        for (int selected = 0; selected <= count; ++selected) {
            long multiplier = modPow(exponent, selected, PHI_FIVE)
                    * modPow(exponent + 1L, count - selected, PHI_FIVE)
                    % PHI_FIVE;
            long weight = coefficient.mod(modulus).longValueExact();
            if ((selected & 1) != 0) {
                weight = (MOD_FIVE - weight) % MOD_FIVE;
            }
            result.add(new Term(multiplier, weight));
            if (selected != count) {
                coefficient = coefficient
                        .multiply(BigInteger.valueOf(count - selected))
                        .divide(BigInteger.valueOf(selected + 1L));
            }
        }
        return result;
    }

    private static long evaluateExponentOneGroup(long exponent, List<Long> coefficients) {
        long power = modPow(2, exponent, MOD_FIVE);
        long result = 0;
        for (long coefficient : coefficients) {
            result = (result + coefficient * power) % MOD_FIVE;
            power = power * power % MOD_FIVE;
        }
        return result;
    }

    private static long solve() {
        int limit = 50_000;
        int exponentOneCount = 0;
        Map<Integer, Integer> groups = new TreeMap<>();
        for (int prime : primesUpTo(limit)) {
            int exponent = maximumExponent(prime, limit);
            if (exponent == 1) {
                ++exponentOneCount;
            } else {
                groups.merge(exponent, 1, Integer::sum);
            }
        }

        int minimumDivisorCount = 1;
        for (Map.Entry<Integer, Integer> entry : groups.entrySet()) {
            for (int index = 0; index < entry.getValue() && minimumDivisorCount < 9; ++index) {
                minimumDivisorCount *= entry.getKey();
            }
        }
        assert minimumDivisorCount >= 9;

        Map<Long, Long> distribution = new HashMap<>();
        distribution.put(1L, 1L);
        for (Map.Entry<Integer, Integer> entry : groups.entrySet()) {
            List<Term> terms = groupTerms(entry.getKey(), entry.getValue());
            Map<Long, Long> next = new HashMap<>();
            for (Map.Entry<Long, Long> state : distribution.entrySet()) {
                for (Term term : terms) {
                    long key = state.getKey() * term.multiplier() % PHI_FIVE;
                    long addition = state.getValue() * term.weight() % MOD_FIVE;
                    next.merge(key, addition, (first, second) -> (first + second) % MOD_FIVE);
                }
            }
            distribution = next;
        }

        List<Long> coefficients = signedBinomialCoefficients(exponentOneCount);
        long residueFive = 0;
        for (Map.Entry<Long, Long> state : distribution.entrySet()) {
            residueFive = (residueFive
                            + state.getValue()
                                    * evaluateExponentOneGroup(state.getKey(), coefficients))
                    % MOD_FIVE;
        }
        long inverse512 = BigInteger.valueOf(MOD_TWO)
                .modInverse(BigInteger.valueOf(MOD_FIVE))
                .longValueExact();
        long multiplier = residueFive * inverse512 % MOD_FIVE;
        return MOD_TWO * multiplier % MODULUS;
    }

    public static void main(String[] args) {
        System.out.println(solve());
    }
}
