/*
Project Euler Problem 746: A Messy Dinner
https://projecteuler.net/problem=746

Answer: 867150922
*/

public final class Problem0746 {
    private static final long MODULUS = 1_000_000_007L;

    private Problem0746() {
    }

    private static long solve(int limit) {
        int maximum = 4 * limit;
        long[] factorial = new long[maximum + 1];
        long[] inverseFactorial = new long[maximum + 1];
        long[] inverse = new long[limit + 1];
        long[] powerFour = new long[limit + 1];
        factorial[0] = 1;
        for (int value = 1; value <= maximum; value++) {
            factorial[value] = factorial[value - 1] * value % MODULUS;
        }
        inverseFactorial[maximum] = power(
                factorial[maximum], MODULUS - 2);
        for (int value = maximum; value > 0; value--) {
            inverseFactorial[value - 1] =
                    inverseFactorial[value] * value % MODULUS;
        }
        inverse[1] = 1;
        for (int value = 2; value <= limit; value++) {
            inverse[value] = MODULUS - MODULUS / value
                    * inverse[(int) (MODULUS % value)] % MODULUS;
        }
        powerFour[0] = 1;
        for (int value = 1; value <= limit; value++) {
            powerFour[value] = 4 * powerFour[value - 1] % MODULUS;
        }

        long total = 0;
        for (int size = 2; size <= limit; size++) {
            total += arrangements(size, factorial, inverseFactorial,
                    inverse, powerFour);
            total %= MODULUS;
        }
        return total;
    }

    private static long arrangements(int size, long[] factorial,
                                     long[] inverseFactorial,
                                     long[] inverse, long[] powerFour) {
        long total = 0;
        long falling = 1;
        for (int together = 0; together <= size; together++) {
            if (together > 0) {
                falling = falling * (size - together + 1) % MODULUS;
            }
            long intervals;
            if (together == 0) {
                intervals = 1;
            } else {
                intervals = 4L * size % MODULUS * inverse[together]
                        % MODULUS
                        * choose(4 * size - 3 * together - 1,
                        together - 1, factorial, inverseFactorial)
                        % MODULUS;
            }
            int remaining = 2 * (size - together);
            long term = falling * intervals % MODULUS
                    * powerFour[together] % MODULUS
                    * factorial[remaining] % MODULUS
                    * factorial[remaining] % MODULUS;
            total += (together & 1) == 0 ? term : -term;
            total %= MODULUS;
        }
        return (2 * ((total + MODULUS) % MODULUS)) % MODULUS;
    }

    private static long choose(int n, int k, long[] factorial,
                               long[] inverseFactorial) {
        if (k < 0 || k > n) {
            return 0;
        }
        return factorial[n] * inverseFactorial[k] % MODULUS
                * inverseFactorial[n - k] % MODULUS;
    }

    private static long power(long base, long exponent) {
        long result = 1;
        long current = base;
        long remaining = exponent;
        while (remaining > 0) {
            if ((remaining & 1) != 0) {
                result = result * current % MODULUS;
            }
            current = current * current % MODULUS;
            remaining >>= 1;
        }
        return result;
    }

    public static void main(String[] args) {
        System.out.println(solve(2_021));
    }
}
