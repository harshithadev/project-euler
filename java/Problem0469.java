/*
Project Euler Problem 469: Empty Chairs
https://projecteuler.net/problem=469

Answer: 0.56766764161831

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/469/
*/

import java.util.Locale;

public class Problem0469 {
    public static String solve() {
        double val = 0.5 * (1.0 + Math.exp(-2.0));
        return String.format(Locale.US, "%.14f", val);
    }

    public static void main(String[] args) {
        System.out.println(solve());
    }
}
