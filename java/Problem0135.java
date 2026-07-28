/*
Project Euler Problem 135: Same Differences
https://projecteuler.net/problem=135

Answer: 4989

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/135/
*/

public class Problem0135 {
    public static void main(String[] args) {
        int limit = 1000000;
        int[] count = new int[limit];
        for (int u = 1; u < limit; u++) {
            int vm = Math.min((limit - 1) / u, 3 * u - 1);
            if (vm < 1)
                continue;
            int v = ((-u) % 4 + 4) % 4;
            if (v == 0)
                v = 4;
            for (; v <= vm; v += 4)
                count[u * v]++;
        }
        int ans = 0;
        for (int n = 1; n < limit; n++)
            if (count[n] == 10)
                ans++;
        System.out.println(ans);
    }
}
