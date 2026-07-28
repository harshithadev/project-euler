/*
Project Euler Problem 301: Nim
https://projecteuler.net/problem=301

Answer: 2178309

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/301/
*/

public class Problem0301 {
    public static String solve() {
        int exponent = 30;
        int bits = exponent + 1;
        long[] fib = new long[bits + 2];
        fib[1] = 1L;
        for (int i = 2; i <= bits + 1; ++i) {
            fib[i] = fib[i - 1] + fib[i - 2];
        }
        return String.valueOf(fib[bits + 1]);
    }

    public static void main(String[] args) {
        System.out.println(solve());
    }
}
