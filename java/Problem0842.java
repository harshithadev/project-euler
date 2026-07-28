/*
Project Euler Problem 842: Irregular Star Polygons
https://projecteuler.net/problem=842

Answer: 885226002

Groups coincident diagonal intersections by multiplicity, then counts Hamiltonian
cycles that contain at least two edges from the corresponding matching.
*/

import java.util.HashMap;
import java.util.Map;

public class Problem0842 {
    private static final long MODULUS = 1_000_000_007L;
    private static final long INVERSE_TWO = 500_000_004L;
    // Coincident intersections computed through different diagonal pairs differ
    // by a few ulps. A 1e-9 grid merges those representations while remaining
    // finer than the separation of distinct intersections for n <= 60.
    private static final double SCALE = 1_000_000_000.0;

    private record Point(long x, long y) {}

    private static long modPow(long base, int exponent) {
        long result = 1;
        while (exponent > 0) {
            if ((exponent & 1) != 0) {
                result = result * base % MODULUS;
            }
            base = base * base % MODULUS;
            exponent >>= 1;
        }
        return result;
    }

    private static long combination(int n, int k) {
        k = Math.min(k, n - k);
        long value = 1;
        for (int i = 1; i <= k; ++i) {
            value = value * (n - k + i) / i;
        }
        return value;
    }

    private static int inverseTriangular(int value) {
        long discriminant = 1L + 8L * value;
        long root = Math.round(Math.sqrt(discriminant));
        if (root * root != discriminant) {
            throw new IllegalStateException("Non-triangular intersection count: " + value);
        }
        return (int) ((1 + root) / 2);
    }

    private static long cyclesAtLeastTwo(int n, int matching, long[] factorials) {
        long allCycles = factorials[n - 1] * INVERSE_TWO % MODULUS;
        long none = 0;
        long exactlyOne = 0;
        for (int chosen = 0; chosen <= matching; ++chosen) {
            long containing = chosen == 0
                    ? allCycles
                    : modPow(2, chosen - 1) * factorials[n - chosen - 1] % MODULUS;
            long term = combination(matching, chosen) % MODULUS * containing % MODULUS;
            none = (none + ((chosen & 1) == 0 ? term : MODULUS - term)) % MODULUS;
            if (chosen > 0) {
                long oneTerm = chosen * term % MODULUS;
                exactlyOne = (exactlyOne
                        + ((chosen & 1) == 1 ? oneTerm : MODULUS - oneTerm))
                        % MODULUS;
            }
        }
        return (allCycles - none - exactlyOne + 2 * MODULUS) % MODULUS;
    }

    private static Map<Integer, Integer> multiplicities(int n) {
        double[] x = new double[n];
        double[] y = new double[n];
        for (int index = 0; index < n; ++index) {
            double angle = 2.0 * Math.PI * index / n;
            x[index] = Math.cos(angle);
            y[index] = Math.sin(angle);
        }

        Map<Point, Integer> intersections = new HashMap<>();
        for (int a = 0; a < n - 3; ++a) {
            double firstX = x[a];
            double firstY = y[a];
            for (int b = a + 1; b < n - 2; ++b) {
                double thirdX = x[b];
                double thirdY = y[b];
                double betweenX = thirdX - firstX;
                double betweenY = thirdY - firstY;
                for (int c = b + 1; c < n - 1; ++c) {
                    double secondX = x[c];
                    double secondY = y[c];
                    double firstDirectionX = secondX - firstX;
                    double firstDirectionY = secondY - firstY;
                    for (int d = c + 1; d < n; ++d) {
                        double secondDirectionX = x[d] - thirdX;
                        double secondDirectionY = y[d] - thirdY;
                        double denominator = firstDirectionX * secondDirectionY
                                - firstDirectionY * secondDirectionX;
                        if (Math.abs(denominator) < 1.0e-18) {
                            continue;
                        }
                        double parameter = (betweenX * secondDirectionY
                                        - betweenY * secondDirectionX)
                                / denominator;
                        Point point = new Point(
                                Math.round((firstX + parameter * firstDirectionX) * SCALE),
                                Math.round((firstY + parameter * firstDirectionY) * SCALE));
                        intersections.merge(point, 1, Integer::sum);
                    }
                }
            }
        }

        Map<Integer, Integer> distribution = new HashMap<>();
        for (int pairCount : intersections.values()) {
            distribution.merge(inverseTriangular(pairCount), 1, Integer::sum);
        }
        return distribution;
    }

    private static long count(int n, long[] factorials) {
        if (n < 4) {
            return 0;
        }
        long result = 0;
        for (Map.Entry<Integer, Integer> entry : multiplicities(n).entrySet()) {
            result += (long) entry.getValue()
                    * cyclesAtLeastTwo(n, entry.getKey(), factorials) % MODULUS;
            result %= MODULUS;
        }
        return result;
    }

    public static void main(String[] args) {
        long[] factorials = new long[61];
        factorials[0] = 1;
        for (int value = 1; value <= 60; ++value) {
            factorials[value] = factorials[value - 1] * value % MODULUS;
        }
        assert count(5, factorials) == 20;
        assert count(8, factorials) == 14_640;

        long answer = 0;
        for (int n = 3; n <= 60; ++n) {
            answer = (answer + count(n, factorials)) % MODULUS;
        }
        System.out.println(answer);
    }
}
