/*
Project Euler Problem 701: Random Connected Area
https://projecteuler.net/problem=701

Answer: 13.51099836

Frontier connectivity DP over the grid. Canonical component labels and sizes are
packed into two primitive words, while each state carries the distribution of
the largest component that has already closed.
*/

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.HashMap;
import java.util.Map;

public class Problem0701 {
    private record Connection(long labels, long sizes) {}

    private record TransitionKey(Connection connection, int column, boolean black) {}

    private record Transition(Connection connection, int closedMaximum) {}

    private record Expectation(long numerator, long denominator) {}

    private static int labelAt(long labels, int column) {
        return (int) (labels >>> (3 * column) & 7L);
    }

    private static int sizeAt(long sizes, int component) {
        return (int) (sizes >>> (6 * (component - 1)) & 63L);
    }

    private static Transition advance(Connection connection, int width, int column, boolean black) {
        int[] labels = new int[width];
        int components = 0;
        for (int index = 0; index < width; ++index) {
            labels[index] = labelAt(connection.labels(), index);
            components = Math.max(components, labels[index]);
        }
        int[] sizes = new int[width + 1];
        for (int component = 1; component <= components; ++component) {
            sizes[component] = sizeAt(connection.sizes(), component);
        }

        int left = column == 0 ? 0 : labels[column - 1];
        int above = labels[column];
        if (!black) {
            labels[column] = 0;
        } else if (left == 0 && above == 0) {
            ++components;
            sizes[components] = 1;
            labels[column] = components;
        } else if (above == 0) {
            ++sizes[left];
            labels[column] = left;
        } else if (left == 0) {
            ++sizes[above];
            labels[column] = above;
        } else if (left == above) {
            ++sizes[left];
            labels[column] = left;
        } else {
            sizes[left] += sizes[above] + 1;
            sizes[above] = 0;
            for (int index = 0; index < width; ++index) {
                if (labels[index] == above) {
                    labels[index] = left;
                }
            }
            labels[column] = left;
        }

        boolean[] present = new boolean[width + 1];
        for (int label : labels) {
            if (label != 0) {
                present[label] = true;
            }
        }
        int closedMaximum = 0;
        for (int component = 1; component <= components; ++component) {
            if (sizes[component] != 0 && !present[component]) {
                closedMaximum = Math.max(closedMaximum, sizes[component]);
                sizes[component] = 0;
            }
        }

        int[] mapping = new int[width + 1];
        int nextComponent = 0;
        long packedLabels = 0;
        long packedSizes = 0;
        for (int columnIndex = 0; columnIndex < width; ++columnIndex) {
            int old = labels[columnIndex];
            if (old == 0) {
                continue;
            }
            if (mapping[old] == 0) {
                mapping[old] = ++nextComponent;
                packedSizes |= (long) sizes[old] << (6 * (nextComponent - 1));
            }
            packedLabels |= (long) mapping[old] << (3 * columnIndex);
        }
        return new Transition(new Connection(packedLabels, packedSizes), closedMaximum);
    }

    private static Expectation expectation(int width, int height) {
        int cells = width * height;
        Connection empty = new Connection(0, 0);
        Map<Connection, long[]> states = new HashMap<>();
        long[] startCounts = new long[cells + 1];
        startCounts[0] = 1;
        states.put(empty, startCounts);
        Map<TransitionKey, Transition> transitionCache = new HashMap<>();

        for (int index = 0; index < cells; ++index) {
            int column = index % width;
            Map<Connection, long[]> nextStates = new HashMap<>();
            for (Map.Entry<Connection, long[]> state : states.entrySet()) {
                for (int colour = 0; colour < 2; ++colour) {
                    boolean black = colour == 1;
                    TransitionKey key = new TransitionKey(state.getKey(), column, black);
                    Transition transition = transitionCache.computeIfAbsent(
                            key, unused -> advance(state.getKey(), width, column, black));
                    long[] target = nextStates.computeIfAbsent(
                            transition.connection(), unused -> new long[cells + 1]);
                    long[] source = state.getValue();
                    for (int maximum = 0; maximum <= cells; ++maximum) {
                        if (source[maximum] != 0) {
                            int updated = Math.max(maximum, transition.closedMaximum());
                            target[updated] += source[maximum];
                        }
                    }
                }
            }
            states = nextStates;
        }

        long numerator = 0;
        for (Map.Entry<Connection, long[]> state : states.entrySet()) {
            int activeMaximum = 0;
            for (int component = 1; component <= width; ++component) {
                activeMaximum = Math.max(activeMaximum, sizeAt(state.getKey().sizes(), component));
            }
            for (int maximum = 0; maximum <= cells; ++maximum) {
                numerator += (long) Math.max(maximum, activeMaximum) * state.getValue()[maximum];
            }
        }
        return new Expectation(numerator, 1L << cells);
    }

    private static String decimalExpectation(int width, int height) {
        Expectation value = expectation(width, height);
        return BigDecimal.valueOf(value.numerator())
                .divide(BigDecimal.valueOf(value.denominator()), 8, RoundingMode.HALF_UP)
                .toPlainString();
    }

    public static void main(String[] args) {
        Expectation twoByTwo = expectation(2, 2);
        assert twoByTwo.numerator() == 30;
        assert twoByTwo.denominator() == 16;
        assert decimalExpectation(4, 4).equals("5.76487732");
        System.out.println(decimalExpectation(7, 7));
    }
}
