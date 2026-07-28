/*
Project Euler Problem 191: Prize Strings
https://projecteuler.net/problem=191

Answer: 1918080160

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/191/
*/

public class Problem0191 {
    public static void main(String[] args) {
        int days = 30;
        long[][] dp = new long[2][3];
        dp[0][0] = 1;
        for (int day = 0; day < days; day++) {
            long[][] nxt = new long[2][3];
            for (int l = 0; l < 2; l++)
                for (int a = 0; a < 3; a++) {
                    long w = dp[l][a];
                    if (w == 0)
                        continue;
                    nxt[l][0] += w;
                    if (a < 2)
                        nxt[l][a + 1] += w;
                    if (l == 0)
                        nxt[1][0] += w;
                }
            dp = nxt;
        }
        long t = 0;
        for (int l = 0; l < 2; l++)
            for (int a = 0; a < 3; a++)
                t += dp[l][a];
        System.out.println(t);
    }
}
