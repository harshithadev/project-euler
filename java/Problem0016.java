/*
Project Euler Problem 16: Power Digit Sum
https://projecteuler.net/problem=16

Answer: 1366

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/16/
*/

import java.math.BigInteger;

public class Problem0016 {
    static int solve(int exponent) {
        BigInteger val = BigInteger.TWO.pow(exponent);
        int sum = 0;
        for (char c : val.toString().toCharArray())
            sum += c - '0';
        return sum;
    }

    public static void main(String[] args) {
        assert solve(15) == 26 : "Checkpoint failed for exponent=15";
        System.out.println(solve(1000));
    }
}
