/*
Project Euler Problem 373: Circumscribed Circles
https://projecteuler.net/problem=373

Answer: 727227472448913
*/

public class Problem0373 {
    static long circumscribedCircleSum(int limit) {
        int[] smallestFactor = new int[limit + 1];
        for (int prime = 2; prime <= limit; prime++) {
            if (smallestFactor[prime] != 0)
                continue;
            smallestFactor[prime] = prime;
            if ((long) prime * prime <= limit) {
                for (int multiple = prime * prime;
                     multiple <= limit;
                     multiple += prime) {
                    if (smallestFactor[multiple] == 0)
                        smallestFactor[multiple] = prime;
                }
            }
        }

        long total = 0;
        for (int radius = 1; radius <= limit; radius++) {
            int remaining = radius;
            long firstProduct = 1;
            long secondProduct = 1;
            long thirdProduct = 1;
            while (remaining > 1) {
                int prime = smallestFactor[remaining];
                int exponent = 0;
                do {
                    remaining /= prime;
                    exponent++;
                } while (remaining % prime == 0);
                if (prime % 4 == 1) {
                    firstProduct *= 3L * exponent * exponent + 3L * exponent + 1;
                    secondProduct *= 2L * exponent + 1;
                    thirdProduct *= 2L * (exponent / 2) + 1;
                }
            }
            if (firstProduct > 1) {
                long triangles =
                        (2 * firstProduct - 3 * secondProduct
                         + 3 * thirdProduct - 2) / 6;
                total += radius * triangles;
            }
        }
        return total;
    }

    public static void main(String[] args) {
        System.out.println(circumscribedCircleSum(10_000_000));
    }
}
