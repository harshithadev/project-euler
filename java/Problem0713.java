/*
Project Euler Problem 713: Turán's Water Heating System
https://projecteuler.net/problem=713

Answer: 788626351539895

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/713/
*/

public class Problem0713 {
    public static String solve() {
        long n = 10000000L;
        long total = 0;
        for (long r = 1; r < n; ++r) {
            long q = n / r;
            long s = n - r * q;
            total += (r * q * (q - 1)) / 2 + s * q;
        }
        return Long.toString(total);
    }

    public static void main(String[] args) {
        System.out.println(solve());
    }
}
