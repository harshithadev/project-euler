/*
Project Euler Problem 704: Factors of Two in Binomial Coefficients
https://projecteuler.net/problem=704

Answer: 501985601490518144

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/704/
*/

import java.math.BigInteger;

public class Problem0704 {
    public static String solve() {
        long N = 10000000000000000L;
        if (N == 0) {
            return "0";
        }

        int K = 63 - Long.numberOfLeadingZeros(N);
        BigInteger ans = BigInteger.ZERO;

        for (int k = 1; k < K; ++k) {
            BigInteger p2 = BigInteger.ONE.shiftLeft(k);
            BigInteger term = BigInteger.valueOf(k - 1).multiply(p2).add(BigInteger.ONE);
            ans = ans.add(term);
        }

        long blockStart = 1L << K;
        long M = N - blockStart + 1L;
        long A = blockStart + 1L;
        long B = N + 1L;

        BigInteger sumMin = BigInteger.ZERO;
        for (int t = 1; t <= K; ++t) {
            long p2 = 1L << t;
            long count = (B / p2) - ((A - 1L) / p2);
            sumMin = sumMin.add(BigInteger.valueOf(count));
        }

        BigInteger valK = BigInteger.valueOf(K);
        BigInteger valM = BigInteger.valueOf(M);
        ans = ans.add(valK.multiply(valM)).subtract(sumMin);

        return ans.toString();
    }

    public static void main(String[] args) {
        System.out.println(solve());
    }
}
