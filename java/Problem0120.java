/*
Project Euler Problem 120: Square Remainders
https://projecteuler.net/problem=120

Answer: 333082500

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/120/
*/

public class Problem0120 {
    public static void main(String[] args) {
        long total=0;
        for(int a=3;a<=1000;a++)total+=(a%2==0)?(long)a*(a-2):(long)a*(a-1);
        System.out.println(total);
    }
}
