/*
Project Euler Problem 726: Falling Bottles
https://projecteuler.net/problem=726

Answer: 578040951

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/726/
*/

public class Problem0726 {
    static final long kMod = 1000000033L;

    static long modPow(long base, long exp) {
        long result = 1;
        while (exp > 0) {
            if ((exp & 1) != 0) {
                result = (result * base) % kMod;
            }
            base = (base * base) % kMod;
            exp >>= 1;
        }
        return result;
    }

    static long modInv(long x) {
        return modPow(x, kMod - 2);
    }

    public static String solve() {
        int limit = 10000;

        long prefix_a = 1;
        long power_part = 1;
        long factorial_tri = 1;
        long pow2 = 1;
        long tri = 0;

        long answer = 0;

        for (int n = 1; n <= limit; ++n) {
            pow2 = (pow2 * 2) % kMod;
            long numer = (pow2 + kMod - 1) % kMod;
            long denom_inv = modInv(2L * n - 1L);
            long a_n = (numer * denom_inv) % kMod;

            prefix_a = (prefix_a * a_n) % kMod;
            power_part = (power_part * prefix_a) % kMod;

            for (int i = 0; i < n; ++i) {
                ++tri;
                factorial_tri = (factorial_tri * tri) % kMod;
            }

            long fn = (factorial_tri * power_part) % kMod;
            answer = (answer + fn) % kMod;
        }

        return Long.toString(answer);
    }

    public static void main(String[] args) {
        System.out.println(solve());
    }
}
