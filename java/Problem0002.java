/*
Project Euler Problem 2: Even Fibonacci Numbers
https://projecteuler.net/problem=2

Answer: 4613732

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/2/
*/

public class Problem0002 {
    static long solve(long limit) {
        long a = 1, b = 2, sum = 0;
        while (b <= limit) {
            if (b % 2 == 0)
                sum += b;
            long next = a + b;
            a = b;
            b = next;
        }
        return sum;
    }

    public static void main(String[] args) {
        assert solve(100) == 44 : "Checkpoint failed for limit=100";
        System.out.println(solve(4000000));
    }
}
