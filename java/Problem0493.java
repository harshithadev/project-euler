/*
Project Euler Problem 493: Under the Rainbow
https://projecteuler.net/problem=493

Answer: 6.818741802

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/493/
*/

public class Problem0493 {
    private static double chooseRatio(int a, int b, int draws) {
        if (draws == 0)
            return 1.0;
        double ratio = 1.0;
        for (int i = 0; i < draws; ++i) {
            ratio *= (double) (a - i) / (double) (b - i);
        }
        return ratio;
    }

    public static void main(String[] args) {
        double missOne = chooseRatio(60, 70, 20);
        double ans = 7.0 * (1.0 - missOne);
        System.out.printf(java.util.Locale.US, "%.9f\n", ans);
    }
}
