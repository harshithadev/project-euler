/*
Project Euler Problem 81: Path Sum: Two Ways
https://projecteuler.net/problem=81

Answer: 427337

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/81/
*/

import java.nio.file.*;
import java.util.*;

public class Problem0081 {
    public static void main(String[] args) throws Exception {
        List<String> lines = Files.readAllLines(Path.of("data/0081_matrix.txt"));
        int n = lines.size();
        int[][] m = new int[n][n];
        for (int i = 0; i < n; i++) {
            String[] parts = lines.get(i).trim().split(",");
            for (int j = 0; j < n; j++)
                m[i][j] = Integer.parseInt(parts[j]);
        }
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) {
                if (i == 0 && j == 0)
                    continue;
                else if (i == 0)
                    m[i][j] += m[i][j - 1];
                else if (j == 0)
                    m[i][j] += m[i - 1][j];
                else
                    m[i][j] += Math.min(m[i - 1][j], m[i][j - 1]);
            }
        System.out.println(m[n - 1][n - 1]);
    }
}
