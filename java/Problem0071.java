/*
Project Euler Problem 71: Ordered Fractions
https://projecteuler.net/problem=71

Answer: 428570

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/71/
*/

public class Problem0071 {
    static long gcd(long a, long b) {
        while (b != 0) {
            long t = b;
            b = a % b;
            a = t;
        }
        return a;
    }

    public static void main(String[] args) {
        long bestN = 0, bestD = 1;
        for (int d = 2; d <= 1000000; d++) {
            long n = (3L * d - 1) / 7;
            if (gcd(n, d) != 1)
                continue;
            if (n * bestD > bestN * d) {
                bestN = n;
                bestD = d;
            }
        }
        System.out.println(bestN);
    }
}
