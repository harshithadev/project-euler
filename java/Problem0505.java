/*
Project Euler Problem 505: Bidirectional Recurrence
https://projecteuler.net/problem=505

Answer: 714591308667615832
*/

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public final class Problem0505 {
    private static final long MASK = (1L << 60) - 1;

    private Problem0505() {
    }

    private static State stateAt(long index) {
        if (index == 0) {
            return new State(0, 0);
        }
        long value = 1;
        long parent = 0;
        int highestBit = 63 - Long.numberOfLeadingZeros(index);
        for (int bit = highestBit - 1; bit >= 0; bit--) {
            long next = ((index >> bit) & 1) != 0
                    ? (2 * value + 3 * parent) & MASK
                    : (3 * value + 2 * parent) & MASK;
            parent = value;
            value = next;
        }
        return new State(value, parent);
    }

    private static long minimax(long value, long parent, int depth,
                                long alpha, long beta) {
        if (depth == 0) {
            return value;
        }
        long left = (3 * value + 2 * parent) & MASK;
        long right = (2 * value + 3 * parent) & MASK;
        boolean maximizing = (depth & 1) != 0;
        if ((maximizing && left < right) || (!maximizing && left > right)) {
            long swap = left;
            left = right;
            right = swap;
        }
        if (depth == 1) {
            return left;
        }
        long first = minimax(left, value, depth - 1, alpha, beta);
        if (maximizing) {
            alpha = Math.max(alpha, first);
            if (alpha >= beta) {
                return alpha;
            }
            return Math.max(alpha,
                    minimax(right, value, depth - 1, alpha, beta));
        }
        beta = Math.min(beta, first);
        if (alpha >= beta) {
            return beta;
        }
        return Math.min(beta,
                minimax(right, value, depth - 1, alpha, beta));
    }

    private static long subtree(long index, int depth) {
        State state = stateAt(index);
        return minimax(state.value(), state.parent(), depth, 0, MASK);
    }

    private static void blocks(long start, int depth, long boundary,
                               List<Block> result) {
        long size = 1L << depth;
        if (start + size <= boundary) {
            result.add(new Block(start, depth, false));
        } else if (start >= boundary) {
            result.add(new Block(start, depth, true));
        } else {
            blocks(start, depth - 1, boundary, result);
            blocks(start + size / 2, depth - 1, boundary, result);
        }
    }

    private static long fold(long start, int depth, Map<Key, Long> values) {
        Long cached = values.get(new Key(start, depth));
        if (cached != null) {
            return cached;
        }
        long half = 1L << (depth - 1);
        long left = fold(start, depth - 1, values);
        long right = fold(start + half, depth - 1, values);
        return (depth & 1) != 0
                ? Math.max(left, right) : Math.min(left, right);
    }

    private static long recurrenceValue(long size) {
        if (size == 1) {
            return 1;
        }
        int height = 63 - Long.numberOfLeadingZeros(2 * size - 1);
        long base = 1L << height;
        long boundary = 2 * size - base;
        List<Block> regions = new ArrayList<>();
        blocks(0, height, boundary, regions);
        Map<Key, Long> values = new HashMap<>();
        for (Block block : regions) {
            long leaf = base + block.start();
            long value;
            if (!block.complement()) {
                value = subtree(leaf >> block.depth(), block.depth());
            } else if (block.depth() == 0) {
                value = MASK - stateAt(leaf >> 1).value();
            } else {
                value = MASK - subtree(
                        leaf >> block.depth(), block.depth() - 1);
            }
            values.put(new Key(block.start(), block.depth()), value);
        }
        long result = fold(0, height, values);
        return (height & 1) != 0 ? MASK - result : result;
    }

    public static void main(String[] args) {
        assert recurrenceValue(4) == 8;
        assert recurrenceValue(10) == MASK - 33;
        assert recurrenceValue(1_000) == 101_881;
        System.out.println(recurrenceValue(1_000_000_000_000L));
    }

    private record State(long value, long parent) {
    }

    private record Block(long start, int depth, boolean complement) {
    }

    private record Key(long start, int depth) {
    }
}
