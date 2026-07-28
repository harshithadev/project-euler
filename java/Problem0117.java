/*
Project Euler Problem 117: Red, Green, and Blue Tiles
https://projecteuler.net/problem=117

Answer: 100808458960497

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/117/
*/

public class Problem0117 {
    public static void main(String[] args) {
        int len=50; long[] dp=new long[len+1]; dp[0]=1;
        for(int n=1;n<=len;n++){dp[n]=dp[n-1];if(n>=2)dp[n]+=dp[n-2];if(n>=3)dp[n]+=dp[n-3];if(n>=4)dp[n]+=dp[n-4];}
        System.out.println(dp[len]);
    }
}
