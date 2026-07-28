/*
Project Euler Problem 781: Feynman Diagrams
https://projecteuler.net/problem=781

Answer: 162450870

Dynamic programming over the number of external legs and connected components.
*/

public class Problem0781 {
    private static final int MODULUS = 1_000_000_007;

    private static int solve(int n) {
        if ((n & 1) != 0) {
            return 0;
        }

        int[] current = new int[n + 3];
        int[] next = new int[n + 3];
        current[2] = 1;
        int length = 3;

        for (int vertices = 4; vertices <= n; vertices += 2) {
            System.arraycopy(current, 0, next, 0, length);
            next[length] = 0;
            next[length + 1] = 0;

            for (int components = length - 2; components >= 1; --components) {
                int value = next[components] + next[components + 1];
                next[components] = value >= MODULUS ? value - MODULUS : value;
            }
            for (int components = 1; components < length; ++components) {
                int index = components + 2;
                long addition = (long) (components + 1) * current[components] % MODULUS;
                int value = next[index] + (int) addition;
                next[index] = value >= MODULUS ? value - MODULUS : value;
            }

            int[] swap = current;
            current = next;
            next = swap;
            length += 2;
        }

        int result = 0;
        for (int index = 0; index < length; ++index) {
            result += current[index];
            if (result >= MODULUS) {
                result -= MODULUS;
            }
        }
        return result;
    }

    public static void main(String[] args) {
        assert solve(4) == 5;
        assert solve(8) == 319;
        System.out.println(solve(50_000));
    }
}
