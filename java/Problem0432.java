/*
Project Euler Problem 432: Totient Sum
https://projecteuler.net/problem=432

Answer: 754862080
*/

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public final class Problem0432 {
    private static final long MODULUS = 1_000_000_000L;
    private static final int SIEVE_LIMIT = 5_000_000;

    private final int[] totient = new int[SIEVE_LIMIT + 1];
    private final int[] prefix = new int[SIEVE_LIMIT + 1];
    private final List<Integer> primes = new ArrayList<>();
    private final Map<Long, Long> phiCache = new HashMap<>();
    private final Map<Long, Long> resultCache = new HashMap<>();
    private final List<Subset> subsets;
    private final long fixedTotient;

    private Problem0432(long fixed) {
        buildTotientTables();
        List<Integer> factors = factor(fixed);
        subsets = subsetProducts(factors);
        fixedTotient = totient[(int) fixed];
    }

    private void buildTotientTables() {
        boolean[] composite = new boolean[SIEVE_LIMIT + 1];
        totient[1] = 1;
        for (int number = 2; number <= SIEVE_LIMIT; number++) {
            if (!composite[number]) {
                primes.add(number);
                totient[number] = number - 1;
            }
            for (int prime : primes) {
                long value = (long) number * prime;
                if (value > SIEVE_LIMIT) {
                    break;
                }
                int product = (int) value;
                composite[product] = true;
                if (number % prime == 0) {
                    totient[product] = totient[number] * prime;
                    break;
                }
                totient[product] = totient[number] * (prime - 1);
            }
        }
        long running = 0;
        for (int number = 1; number <= SIEVE_LIMIT; number++) {
            running = (running + totient[number]) % MODULUS;
            prefix[number] = (int) running;
        }
    }

    private List<Integer> factor(long value) {
        List<Integer> factors = new ArrayList<>();
        long remainder = value;
        for (int prime : primes) {
            if ((long) prime * prime > remainder) {
                break;
            }
            if (remainder % prime == 0) {
                factors.add(prime);
                while (remainder % prime == 0) {
                    remainder /= prime;
                }
            }
        }
        if (remainder > 1) {
            factors.add((int) remainder);
        }
        return factors;
    }

    private static List<Subset> subsetProducts(List<Integer> factors) {
        List<Subset> result = new ArrayList<>();
        for (int mask = 1; mask < 1 << factors.size(); mask++) {
            long product = 1;
            int parity = 0;
            for (int index = 0; index < factors.size(); index++) {
                if ((mask & 1 << index) != 0) {
                    product *= factors.get(index);
                    parity ^= 1;
                }
            }
            result.add(new Subset(product, parity == 1 ? 1 : -1));
        }
        result.sort((left, right) -> Long.compare(left.product(), right.product()));
        return result;
    }

    private long summatoryPhi(long value) {
        if (value <= SIEVE_LIMIT) {
            return prefix[(int) value];
        }
        Long cached = phiCache.get(value);
        if (cached != null) {
            return cached;
        }

        long first = value;
        long second = value + 1;
        if ((first & 1) == 0) {
            first /= 2;
        } else {
            second /= 2;
        }
        long answer = (first % MODULUS) * (second % MODULUS) % MODULUS;
        long root = (long) Math.sqrt(value);
        while ((root + 1) * (root + 1) <= value) {
            root++;
        }
        while (root * root > value) {
            root--;
        }
        long upper = value / root;
        for (int small = 1; small < upper; small++) {
            long count = value / small - value / (small + 1L);
            answer = normalize(answer
                    - prefix[small] * (count % MODULUS) % MODULUS);
        }
        for (long divisor = 2; divisor <= root; divisor++) {
            answer = normalize(answer - summatoryPhi(value / divisor));
        }
        phiCache.put(value, answer);
        return answer;
    }

    private long result(long value) {
        if (value == 1) {
            return fixedTotient;
        }
        Long cached = resultCache.get(value);
        if (cached != null) {
            return cached;
        }
        long answer = fixedTotient * summatoryPhi(value) % MODULUS;
        for (Subset subset : subsets) {
            if (subset.product() > value) {
                break;
            }
            answer = normalize(answer + subset.sign() * result(value / subset.product()));
        }
        resultCache.put(value, answer);
        return answer;
    }

    private static long normalize(long value) {
        value %= MODULUS;
        return value < 0 ? value + MODULUS : value;
    }

    public static void main(String[] args) {
        Problem0432 solver = new Problem0432(510_510);
        System.out.printf("%09d%n", solver.result(100_000_000_000L));
    }

    private record Subset(long product, int sign) {
    }
}
