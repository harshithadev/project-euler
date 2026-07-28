/*
Project Euler Problem 470: Super Ramvok
https://projecteuler.net/problem=470

Answer: 147668794
*/

public class Problem0470 {
    static double ramvokProfit(int[] values, double cost) {
        if (cost == 0)
            return values[values.length - 1];
        double best = 0;
        double expectation = 0;
        int turnsLimit = (int) (values[values.length - 1] / cost) + 2;
        for (int turns = 1; turns <= turnsLimit; turns++) {
            double total = 0;
            for (int value : values)
                total += Math.max(value, expectation);
            expectation = total / values.length;
            best = Math.max(best, expectation - cost * turns);
        }
        return best;
    }

    static double[] maskProfits(int mask, int dimension) {
        int visible = Integer.bitCount(mask);
        int[] values = new int[visible];
        int at = 0;
        for (int face = 0; face < dimension; face++) {
            if ((mask & (1 << face)) != 0)
                values[at++] = face + 1;
        }

        double[] best = new double[dimension + 1];
        best[0] = values[values.length - 1];
        int[] prefix = new int[values.length];
        int total = 0;
        for (int i = 0; i < values.length; i++) {
            total += values[i];
            prefix[i] = total;
        }

        double expectation = 0;
        int below = 0;
        for (int turns = 1; turns <= values[values.length - 1]; turns++) {
            while (below < values.length && values[below] < expectation)
                below++;
            int lowerSum = below == 0 ? 0 : prefix[below - 1];
            expectation =
                    (expectation * below + total - lowerSum) / values.length;
            int maximumCost =
                    Math.min(dimension, (int) (expectation / turns));
            for (int cost = 1; cost <= maximumCost; cost++) {
                best[cost] =
                        Math.max(best[cost], expectation - (double) cost * turns);
            }
        }
        return best;
    }

    static double[] visitCounts(int dimension) {
        double[][] matrix = new double[dimension][2 * dimension];
        for (int state = 1; state <= dimension; state++) {
            int row = state - 1;
            matrix[row][row] = 1;
            matrix[row][dimension + row] = 1;
            if (state > 1)
                matrix[row][state - 2] -= (double) state / dimension;
            if (state < dimension)
                matrix[row][state] -= (double) (dimension - state) / dimension;
        }

        for (int column = 0; column < dimension; column++) {
            int pivot = column;
            for (int row = column + 1; row < dimension; row++) {
                if (Math.abs(matrix[row][column])
                        > Math.abs(matrix[pivot][column])) {
                    pivot = row;
                }
            }
            double[] temporary = matrix[column];
            matrix[column] = matrix[pivot];
            matrix[pivot] = temporary;

            double factor = matrix[column][column];
            for (int index = 0; index < 2 * dimension; index++)
                matrix[column][index] /= factor;
            for (int row = 0; row < dimension; row++) {
                if (row == column)
                    continue;
                factor = matrix[row][column];
                for (int index = 0; index < 2 * dimension; index++)
                    matrix[row][index] -= factor * matrix[column][index];
            }
        }

        double[] result = new double[dimension + 1];
        System.arraycopy(
                matrix[dimension - 1], dimension, result, 1, dimension);
        return result;
    }

    static long combination(int n, int k) {
        k = Math.min(k, n - k);
        long result = 1;
        for (int i = 1; i <= k; i++)
            result = result * (n - k + i) / i;
        return result;
    }

    static double[] superRamvok(int dimension) {
        double[] visits = visitCounts(dimension);
        double[][] profitSums = new double[dimension + 1][dimension + 1];
        for (int mask = 1; mask < (1 << dimension); mask++) {
            int visible = Integer.bitCount(mask);
            double[] profits = maskProfits(mask, dimension);
            for (int cost = 0; cost <= dimension; cost++)
                profitSums[visible][cost] += profits[cost];
        }

        double[] totals = new double[dimension + 1];
        for (int cost = 0; cost <= dimension; cost++) {
            for (int visible = 1; visible <= dimension; visible++) {
                totals[cost] += visits[visible] * profitSums[visible][cost]
                        / combination(dimension, visible);
            }
        }
        return totals;
    }

    static long combinedProfit(int maximumDimension) {
        double total = 0;
        for (int dimension = 4; dimension <= maximumDimension; dimension++) {
            for (double value : superRamvok(dimension))
                total += value;
        }
        return Math.round(total);
    }

    public static void main(String[] args) {
        assert Math.abs(ramvokProfit(new int[] {1, 2, 3, 4}, 0.2) - 2.65)
                < 1e-9;
        assert Math.abs(superRamvok(6)[1] - 208.3) < 1e-6;
        System.out.println(combinedProfit(20));
    }
}
