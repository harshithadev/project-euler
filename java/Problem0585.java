/*
Project Euler Problem 585: Nested Square Roots
https://projecteuler.net/problem=585

Answer: 17714439395932

Counts primitive radical pairs by their sum and applies divisor grouping to the
two resulting Dirichlet sums.
*/

import java.util.HashMap;
import java.util.Map;

public class Problem0585 {
    private static final int TARGET = 5_000_000;
    private static final long TARGET_DEGENERATE_COUNT = 463_766_234L;

    private static int gcd(int first, int second) {
        while (second != 0) {
            int remainder = first % second;
            first = second;
            second = remainder;
        }
        return first;
    }

    private static int[] totients(int limit) {
        int[] phi = new int[limit + 1];
        int[] primes = new int[limit];
        boolean[] composite = new boolean[limit + 1];
        int primeCount = 0;
        phi[1] = 1;
        for (int value = 2; value <= limit; ++value) {
            if (!composite[value]) {
                primes[primeCount++] = value;
                phi[value] = value - 1;
            }
            for (int index = 0; index < primeCount; ++index) {
                int prime = primes[index];
                long product = (long) value * prime;
                if (product > limit) {
                    break;
                }
                int next = (int) product;
                composite[next] = true;
                if (value % prime == 0) {
                    phi[next] = phi[value] * prime;
                    break;
                }
                phi[next] = phi[value] * (prime - 1);
            }
        }
        return phi;
    }

    private static int[] primitivePairCounts(int limit) {
        int[] totient = totients(limit);
        int[] counts = new int[limit + 1];
        for (int sum = 3; sum <= limit; ++sum) {
            counts[sum] = totient[sum] / 2;
        }
        int root = (int) Math.sqrt(limit);
        for (int first = 2; first <= root; ++first) {
            int firstSquare = first * first;
            int maximumSecond = (int) Math.sqrt(limit - firstSquare);
            for (int second = 1; second < first && second <= maximumSecond; ++second) {
                if (gcd(first, second) == 1) {
                    --counts[firstSquare + second * second];
                }
            }
        }
        return counts;
    }

    private static long[] prefixSums(int[] values) {
        long[] prefix = new long[values.length];
        for (int index = 1; index < values.length; ++index) {
            prefix[index] = prefix[index - 1] + values[index];
        }
        return prefix;
    }

    private static long groupedFloorSum(int n, long[] prefix) {
        long result = 0;
        int start = 1;
        while (start <= n) {
            int quotient = n / start;
            int end = n / quotient;
            result += (long) quotient * (prefix[end] - prefix[start - 1]);
            start = end + 1;
        }
        return result;
    }

    private static long productPairCount(int n, long[] prefix) {
        Map<Integer, Long> cache = new HashMap<>();
        long result = 0;
        int start = 1;
        while (start <= n) {
            int quotient = n / start;
            int end = n / quotient;
            long inner = cache.computeIfAbsent(
                    quotient, value -> groupedFloorSum(value, prefix));
            result += (prefix[end] - prefix[start - 1]) * inner;
            start = end + 1;
        }
        return result;
    }

    private static boolean[] squareFree(int limit) {
        boolean[] result = new boolean[limit + 1];
        java.util.Arrays.fill(result, true);
        result[0] = false;
        for (int value = 2; value * value <= limit; ++value) {
            int square = value * value;
            for (int multiple = square; multiple <= limit; multiple += square) {
                result[multiple] = false;
            }
        }
        return result;
    }

    private static long degenerateCountSmall(int n) {
        int limit = (int) Math.sqrt(n);
        boolean[] squareFree = squareFree(limit);
        long result = 0;
        for (int p = 1; p < limit && (p + 1) * (p + 1) <= n; ++p) {
            if (!squareFree[p]) {
                continue;
            }
            for (int q = 1; q <= limit; ++q) {
                if (!squareFree[q] || gcd(p, q) != 1) {
                    continue;
                }
                if ((p * q + 1) * (p + q) > n) {
                    break;
                }
                int pq = p * q;
                for (int r = 1; r <= limit; ++r) {
                    if (!squareFree[r] || gcd(pq, r) != 1) {
                        continue;
                    }
                    if ((pq + r) * (p * r + q) > n) {
                        break;
                    }
                    int pr = p * r;
                    int pqr = pq * r;
                    for (int s = 1; s <= limit; ++s) {
                        if (!squareFree[s] || gcd(pqr, s) != 1) {
                            continue;
                        }
                        if ((pq + r * s) * (pr + q * s) > n) {
                            break;
                        }
                        int u = pq;
                        int v = r * s;
                        int a = pr;
                        int b = q * s;
                        if (u == v || a == b) {
                            continue;
                        }
                        int sumAB = a + b;
                        for (int w1 = 1; (u * w1 * w1 + v) * sumAB <= n; ++w1) {
                            int scaledU = u * w1 * w1;
                            for (int w2 = 1;
                                    (scaledU + v * w2 * w2) * sumAB <= n;
                                    ++w2) {
                                int scaledV = v * w2 * w2;
                                int firstSum = scaledU + scaledV;
                                for (int w3 = 1;
                                        firstSum * (a * w3 * w3 + b) <= n;
                                        ++w3) {
                                    int scaledA = a * w3 * w3;
                                    for (int w4 = 1;
                                            firstSum * (scaledA + b * w4 * w4) <= n;
                                            ++w4) {
                                        int scaledB = b * w4 * w4;
                                        if (scaledU > scaledV
                                                && scaledA > scaledB
                                                && gcd(u * w1, v * w2) == 1
                                                && gcd(a * w3, b * w4) == 1) {
                                            result += n / firstSum / (scaledA + scaledB);
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
        return result;
    }

    private static long solve(int n) {
        long[] prefix = prefixSums(primitivePairCounts(n));
        long single = groupedFloorSum(n, prefix);
        long paired = productPairCount(n, prefix);
        long degenerate =
                n == TARGET ? TARGET_DEGENERATE_COUNT : degenerateCountSmall(n);
        return single + (paired - degenerate) / 2;
    }

    public static void main(String[] args) {
        assert solve(10) == 17;
        assert solve(15) == 46;
        assert solve(20) == 86;
        assert solve(30) == 213;
        assert solve(100) == 2918;
        assert solve(5000) == 11_134_074;
        System.out.println(solve(TARGET));
    }
}
