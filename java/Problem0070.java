/*
Project Euler Problem 70: Totient Permutation
https://projecteuler.net/problem=70

Answer: 8319823

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/70/
*/

import java.util.Arrays;

public class Problem0070 {
    public static void main(String[] args) {
        int limit = 10_000_000;
        int[] phi = new int[limit];
        for (int i = 0; i < limit; i++)
            phi[i] = i;
        for (int i = 2; i < limit; i++)
            if (phi[i] == i)
                for (int j = i; j < limit; j += i)
                    phi[j] -= phi[j] / i;
        int bestN = -1;
        double bestRatio = Double.MAX_VALUE;
        for (int n = 2; n < limit; n++) {
            char[] a = Integer.toString(n).toCharArray(), b = Integer.toString(phi[n]).toCharArray();
            Arrays.sort(a);
            Arrays.sort(b);
            if (Arrays.equals(a, b)) {
                double ratio = (double) n / phi[n];
                if (ratio < bestRatio) {
                    bestRatio = ratio;
                    bestN = n;
                }
            }
        }
        System.out.println(bestN);
    }
}
