/*
Project Euler Problem 207: Integer Partition Equations
https://projecteuler.net/problem=207

Answer: 44043947822

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/207/
*/

public class Problem0207 {
    public static void main(String[] args) {
        long denominator = 12345;
        long p = 1, nextPow2 = 4;
        for (long m = 2;; m++) {
            if (m == nextPow2) {
                p++;
                nextPow2 <<= 1;
            }
            if (p * denominator < (m - 1)) {
                System.out.println(m * (m - 1));
                return;
            }
        }
    }
}
