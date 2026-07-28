/*
Project Euler Problem 519: Tricoloured Coin Fountains
https://projecteuler.net/problem=519

Answer: 804739330
*/

public final class Problem0519 {
    private static final long MODULUS = 1_000_000_000L;

    private Problem0519() {
    }

    private static long fountains(int coins) {
        int maximumHeight = (int) Math.sqrt(2L * coins) + 2;
        int bufferSize = maximumHeight + 3;
        long[][] table = new long[bufferSize][maximumHeight + 2];
        table[1][1] = 3;
        for (int used = 1; used < coins; used++) {
            long[] row = table[used % bufferSize];
            int maximum = Math.min(maximumHeight,
                    (int) Math.sqrt(2L * used) + 1);
            long[] suffix = new long[maximum + 3];
            for (int height = maximum; height > 0; height--) {
                suffix[height] = (suffix[height + 1] + row[height]) % MODULUS;
            }
            int remaining = coins - used;
            add(table[(used + 1) % bufferSize], 1, 2 * suffix[1]);
            if (remaining >= 2) {
                add(table[(used + 2) % bufferSize], 2,
                        suffix[1] + row[1]);
            }
            int end = Math.min(maximum + 1, remaining);
            for (int height = 3; height <= end; height++) {
                add(table[(used + height) % bufferSize],
                        height, suffix[height - 1]);
            }
            for (int height = 1; height <= maximum; height++) {
                row[height] = 0;
            }
        }
        long total = 0;
        for (long value : table[coins % bufferSize]) {
            total = (total + value) % MODULUS;
        }
        return total;
    }

    private static void add(long[] row, int index, long value) {
        row[index] = (row[index] + value) % MODULUS;
    }

    public static void main(String[] args) {
        assert fountains(4) == 48;
        assert fountains(10) == 17_760;
        System.out.println(fountains(20_000));
    }
}
