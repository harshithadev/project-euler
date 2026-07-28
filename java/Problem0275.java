/*
Project Euler Problem 275: Balanced Sculptures
https://projecteuler.net/problem=275

Answer: 15030564
*/

public final class Problem0275 {
    private final int order;
    private final int[] xOf;
    private final int[][] neighbours;
    private final int[] degrees;
    private final boolean[] seen;
    private final int[] queue;

    private Problem0275(int order, boolean symmetric) {
        this.order = order;
        int extent = order - 1;
        int width = 2 * extent + 1;
        int gridSize = width * order;
        xOf = new int[gridSize];
        neighbours = new int[gridSize][4];
        degrees = new int[gridSize];
        seen = new boolean[gridSize];
        queue = new int[8 * order + 50];

        for (int y = 0; y < order; y++) {
            for (int column = 0; column < width; column++) {
                int cell = y * width + column;
                int x = column - extent;
                xOf[cell] = x;
                if (symmetric && x < 0) {
                    continue;
                }
                int degree = 0;
                if (column > 0 && (!symmetric || column > extent)) {
                    neighbours[cell][degree++] = cell - 1;
                }
                if (column + 1 < width) {
                    neighbours[cell][degree++] = cell + 1;
                }
                if (y > 0) {
                    neighbours[cell][degree++] = cell - width;
                }
                if (y + 1 < order) {
                    neighbours[cell][degree++] = cell + width;
                }
                degrees[cell] = degree;
            }
        }
    }

    private long enumerate(boolean symmetric) {
        int root = order - 1;
        seen[root] = true;
        int end = 0;
        for (int index = 0; index < degrees[root]; index++) {
            int neighbour = neighbours[root][index];
            seen[neighbour] = true;
            queue[end++] = neighbour;
        }
        if (symmetric) {
            return symmetricSearch(0, end, 1);
        }
        return totalSearch(0, end, 1, 0, 0, 0);
    }

    private long totalSearch(int begin, int end, int size, int moment,
                             int minimumX, int maximumX) {
        if (size == order) {
            return moment == 0 ? 1 : 0;
        }
        int remaining = order - size;
        if (moment + remaining * (minimumX - remaining) > 0
                || moment + remaining * (maximumX + remaining) < 0) {
            return 0;
        }

        long count = 0;
        for (int index = begin; index < end; index++) {
            int cell = queue[index];
            int added = addUnseenNeighbours(cell, end);
            int x = xOf[cell];
            count += totalSearch(index + 1, end + added, size + 1,
                    moment + x, Math.min(minimumX, x), Math.max(maximumX, x));
            undo(end, added);
        }
        return count;
    }

    private long symmetricSearch(int begin, int end, int size) {
        if (size == order) {
            return 1;
        }
        long count = 0;
        for (int index = begin; index < end; index++) {
            int cell = queue[index];
            int newSize = size + (xOf[cell] == 0 ? 1 : 2);
            if (newSize > order) {
                continue;
            }
            int added = addUnseenNeighbours(cell, end);
            count += symmetricSearch(index + 1, end + added, newSize);
            undo(end, added);
        }
        return count;
    }

    private int addUnseenNeighbours(int cell, int end) {
        int added = 0;
        for (int index = 0; index < degrees[cell]; index++) {
            int neighbour = neighbours[cell][index];
            if (!seen[neighbour]) {
                seen[neighbour] = true;
                queue[end + added++] = neighbour;
            }
        }
        return added;
    }

    private void undo(int end, int added) {
        for (int index = end; index < end + added; index++) {
            seen[queue[index]] = false;
        }
    }

    private static long balancedSculptures(int order) {
        long total = new Problem0275(order, false).enumerate(false);
        long symmetric = new Problem0275(order, true).enumerate(true);
        return (total + symmetric) / 2;
    }

    public static void main(String[] args) {
        System.out.println(balancedSculptures(18));
    }
}
