/*
Project Euler Problem 689: Binary Series
https://projecteuler.net/problem=689

Answer: 0.56565454

Uses characteristic-function inversion and adaptive Simpson integration.
*/

import java.util.ArrayDeque;
import java.util.Locale;
import java.util.function.DoubleUnaryOperator;

public class Problem0689 {
    private record Interval(
            double left,
            double right,
            double fLeft,
            double fMid,
            double fRight,
            double simpson,
            double epsilon) {}

    private static double adaptiveSimpson(
            DoubleUnaryOperator function, double left, double right, double epsilon) {
        double fLeft = function.applyAsDouble(left);
        double fRight = function.applyAsDouble(right);
        double mid = (left + right) * 0.5;
        double fMid = function.applyAsDouble(mid);
        double simpson = (right - left) * (fLeft + 4.0 * fMid + fRight) / 6.0;

        ArrayDeque<Interval> stack = new ArrayDeque<>();
        stack.push(new Interval(left, right, fLeft, fMid, fRight, simpson, epsilon));
        double total = 0.0;
        int iterations = 0;

        while (!stack.isEmpty()) {
            Interval interval = stack.pop();
            double a = interval.left();
            double b = interval.right();
            double m = (a + b) * 0.5;
            double leftMid = (a + m) * 0.5;
            double rightMid = (m + b) * 0.5;
            double fLeftMid = function.applyAsDouble(leftMid);
            double fRightMid = function.applyAsDouble(rightMid);

            double leftSimpson = (m - a)
                    * (interval.fLeft() + 4.0 * fLeftMid + interval.fMid()) / 6.0;
            double rightSimpson = (b - m)
                    * (interval.fMid() + 4.0 * fRightMid + interval.fRight()) / 6.0;
            double refined = leftSimpson + rightSimpson;

            if (++iterations > 2_000_000) {
                throw new IllegalStateException("Integration did not converge");
            }
            if (Math.abs(refined - interval.simpson()) <= 15.0 * interval.epsilon()) {
                total += refined + (refined - interval.simpson()) / 15.0;
            } else {
                double halfEpsilon = interval.epsilon() * 0.5;
                stack.push(new Interval(
                        m,
                        b,
                        interval.fMid(),
                        fRightMid,
                        interval.fRight(),
                        rightSimpson,
                        halfEpsilon));
                stack.push(new Interval(
                        a,
                        m,
                        interval.fLeft(),
                        fLeftMid,
                        interval.fMid(),
                        leftSimpson,
                        halfEpsilon));
            }
        }
        return total;
    }

    private static double solve() {
        double cutoff = 0.5;
        double mean = Math.PI * Math.PI / 12.0;
        double beta = mean - cutoff;
        int terms = 200;
        double[] inverseTwiceSquares = new double[terms];
        double partialFourthPowers = 0.0;
        for (int i = 1; i <= terms; ++i) {
            double square = (double) i * i;
            inverseTwiceSquares[i - 1] = 1.0 / (2.0 * square);
            partialFourthPowers += 1.0 / (square * square);
        }
        double zetaFour = Math.pow(Math.PI, 4.0) / 90.0;
        double tailFourthPowers = zetaFour - partialFourthPowers;

        DoubleUnaryOperator integrand = t -> {
            if (t == 0.0) {
                return beta;
            }
            double product = 1.0;
            for (double coefficient : inverseTwiceSquares) {
                product *= Math.cos(t * coefficient);
            }
            product *= Math.exp(-t * t * tailFourthPowers / 8.0);
            return Math.sin(beta * t) / t * product;
        };

        double integral = adaptiveSimpson(integrand, 0.0, 1200.0, 1.0e-12);
        return 0.5 + integral / Math.PI;
    }

    public static void main(String[] args) {
        System.out.printf(Locale.ROOT, "%.8f%n", solve());
    }
}
