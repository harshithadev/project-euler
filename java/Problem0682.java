/*
Project Euler Problem 682: $5$-Smooth Pairs
https://projecteuler.net/problem=682

Answer: 290872710

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/682/
*/

public class Problem0682 {
    public static String solve() {
        int n = 10000000;
        long MOD = 1000000007L;
        long[] a = new long[n + 1];

        long[] num = new long[13];
        num[0] = 1;
        num[1] = -1;
        num[4] = 1;
        num[5] = 1;
        num[6] = -2;
        num[7] = 1;
        num[8] = 1;
        num[11] = -1;
        num[12] = 1;

        for (int i = 0; i < 13; i++) {
            num[i] = (num[i] % MOD + MOD) % MOD;
        }

        for (int i = 0; i <= n; ++i) {
            long v = (i <= 12) ? num[i] : 0L;

            if (i >= 1)
                v += a[i - 1];
            if (i >= 6)
                v += a[i - 6];
            if (i >= 9)
                v -= a[i - 9];
            if (i >= 10)
                v += a[i - 10];
            if (i >= 11)
                v -= a[i - 11];
            if (i >= 13)
                v -= a[i - 13];
            if (i >= 19)
                v += a[i - 19];
            if (i >= 21)
                v += a[i - 21];
            if (i >= 22)
                v -= a[i - 22];
            if (i >= 23)
                v += a[i - 23];
            if (i >= 26)
                v -= a[i - 26];
            if (i >= 31)
                v -= a[i - 31];
            if (i >= 32)
                v += a[i - 32];

            v %= MOD;
            if (v < 0)
                v += MOD;
            a[i] = v;
        }

        return Long.toString(a[n]);
    }

    public static void main(String[] args) {
        System.out.println(solve());
    }
}
