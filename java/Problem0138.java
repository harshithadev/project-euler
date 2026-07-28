/*
Project Euler Problem 138: Special Isosceles Triangles
https://projecteuler.net/problem=138

Answer: 1118049290473932

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/138/
*/

public class Problem0138 {
    public static void main(String[] args) {
        int count = 12;
        long a = 17, b = 305, sum = a;
        for (int i = 2; i <= count; i++) {
            sum += b;
            long c = 18 * b - a;
            a = b;
            b = c;
        }
        System.out.println(sum);
    }
}
