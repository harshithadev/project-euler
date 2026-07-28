/*
Project Euler Problem 73: Counting Fractions in a Range
https://projecteuler.net/problem=73

Answer: 7295372

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/73/
*/

public class Problem0073 {
    static long countBetween(int a, int b, int c, int d, int limit) {
        int num = a + c, den = b + d;
        if (den > limit)
            return 0;
        return 1 + countBetween(a, b, num, den, limit) + countBetween(num, den, c, d, limit);
    }

    public static void main(String[] args) {
        System.out.println(countBetween(1, 3, 1, 2, 12000));
    }
}
