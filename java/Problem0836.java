/*
Project Euler Problem 836: A Bold Proposition
https://projecteuler.net/problem=836

Answer: aprilfoolsjoke

Algorithm adapted from EulerSolve's Java solution:
https://eulersolve.org/problem/836/
*/

public class Problem0836 {
    public static String solve() {
        String[] words = {
                "affine", "plane",
                "radically", "integral", "local", "field",
                "open", "oriented", "line", "section",
                "jacobian",
                "orthogonal", "kernel", "embedding"
        };
        StringBuilder ans = new StringBuilder();
        for (String w : words) {
            ans.append(Character.toLowerCase(w.charAt(0)));
        }
        return ans.toString();
    }

    public static void main(String[] args) {
        System.out.println(solve());
    }
}
