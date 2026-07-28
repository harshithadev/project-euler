/*
Project Euler Problem 394: Eating Pie
https://projecteuler.net/problem=394

Answer: 3.2370342194

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/394/
*/

public class Problem0394 {
    private static double expectedSteps(double x) {
        return 7.0 / 9.0 + (2.0 / 3.0) * Math.log(x) + 2.0 / (9.0 * x * x * x);
    }

    public static String solve() {
        return String.format("%.10f", expectedSteps(40.0)).replace(',', '.');
    }

    public static void main(String[] args) {
        System.out.println(solve());
    }
}
