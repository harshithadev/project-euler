/*
Project Euler Problem 97: Large Non-Mersenne Prime
https://projecteuler.net/problem=97

Answer: 8739992577

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/97/
*/

import java.math.BigInteger;

public class Problem0097 {
    public static void main(String[] args) {
        BigInteger mod = BigInteger.TEN.pow(10);
        BigInteger result = BigInteger.valueOf(28433).multiply(BigInteger.TWO.modPow(BigInteger.valueOf(7830457), mod))
                .add(BigInteger.ONE).mod(mod);
        System.out.println(result);
    }
}
