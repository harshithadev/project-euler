/*
Project Euler Problem 766: Sliding Block Puzzle
https://projecteuler.net/problem=766

Answer: 2613742

Breadth-first search over canonical configurations. Anchors of indistinguishable
pieces are sorted within each shape group and packed into a 70-bit state.
*/

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

public class Problem0766 {
    private record State(long low, long high) {}

    private record Shape(int count, int startIndex, int[] masks, int[][] limits) {}

    private static final class Puzzle {
        private final int width;
        private final int height;
        private final List<Shape> shapes;
        private final State initial;

        Puzzle(
                int width,
                int height,
                int[][][] offsets,
                int[] counts,
                int[][] initialPositions) {
            this.width = width;
            this.height = height;
            shapes = new ArrayList<>();
            int startIndex = 0;
            State state = new State(0, 0);

            for (int shapeIndex = 0; shapeIndex < offsets.length; ++shapeIndex) {
                int cells = width * height;
                int[] masks = new int[cells];
                int[][] limits = new int[cells][];
                for (int position = 0; position < cells; ++position) {
                    int x = position % width;
                    int y = position / width;
                    int mask = 0;
                    boolean valid = true;
                    int up = Integer.MAX_VALUE;
                    int down = Integer.MAX_VALUE;
                    int left = Integer.MAX_VALUE;
                    int right = Integer.MAX_VALUE;
                    for (int[] offset : offsets[shapeIndex]) {
                        int cellX = x + offset[0];
                        int cellY = y + offset[1];
                        if (cellX < 0 || cellX >= width || cellY < 0 || cellY >= height) {
                            valid = false;
                            break;
                        }
                        mask |= 1 << (cellY * width + cellX);
                        up = Math.min(up, cellY);
                        down = Math.min(down, height - 1 - cellY);
                        left = Math.min(left, cellX);
                        right = Math.min(right, width - 1 - cellX);
                    }
                    if (valid) {
                        masks[position] = mask;
                        limits[position] = new int[] {up, down, left, right};
                    }
                }

                int[] positions = initialPositions[shapeIndex].clone();
                Arrays.sort(positions);
                Shape shape = new Shape(counts[shapeIndex], startIndex, masks, limits);
                shapes.add(shape);
                for (int index = 0; index < positions.length; ++index) {
                    state = setAnchor(state, startIndex + index, positions[index]);
                }
                startIndex += counts[shapeIndex];
            }
            initial = state;
        }

        private static int anchor(State state, int index) {
            int shift = 5 * index;
            if (shift <= 59) {
                return (int) (state.low() >>> shift & 31L);
            }
            if (shift >= 64) {
                return (int) (state.high() >>> (shift - 64) & 31L);
            }
            int lowBits = 64 - shift;
            long lowPart = state.low() >>> shift;
            long highPart = state.high() << lowBits;
            return (int) ((lowPart | highPart) & 31L);
        }

        private static State setAnchor(State state, int index, int value) {
            int shift = 5 * index;
            long low = state.low();
            long high = state.high();
            if (shift <= 59) {
                long mask = 31L << shift;
                low = (low & ~mask) | ((long) value << shift);
            } else if (shift >= 64) {
                int highShift = shift - 64;
                long mask = 31L << highShift;
                high = (high & ~mask) | ((long) value << highShift);
            } else {
                int lowBits = 64 - shift;
                int highBits = 5 - lowBits;
                long lowMask = ((1L << lowBits) - 1) << shift;
                long highMask = (1L << highBits) - 1;
                low = (low & ~lowMask) | (((long) value & ((1L << lowBits) - 1)) << shift);
                high = (high & ~highMask) | ((long) value >>> lowBits);
            }
            return new State(low, high);
        }

        private int countReachable() {
            Set<State> seen = new HashSet<>(4_000_000);
            ArrayDeque<State> queue = new ArrayDeque<>();
            seen.add(initial);
            queue.add(initial);
            int[] deltas = {-width, width, -1, 1};

            while (!queue.isEmpty()) {
                State state = queue.removeFirst();
                int[][] decoded = new int[shapes.size()][];
                int occupied = 0;
                for (int shapeIndex = 0; shapeIndex < shapes.size(); ++shapeIndex) {
                    Shape shape = shapes.get(shapeIndex);
                    int[] positions = new int[shape.count()];
                    for (int index = 0; index < shape.count(); ++index) {
                        positions[index] = anchor(state, shape.startIndex() + index);
                        occupied |= shape.masks()[positions[index]];
                    }
                    decoded[shapeIndex] = positions;
                }

                for (int shapeIndex = 0; shapeIndex < shapes.size(); ++shapeIndex) {
                    Shape shape = shapes.get(shapeIndex);
                    int[] positions = decoded[shapeIndex];
                    for (int piece = 0; piece < shape.count(); ++piece) {
                        int position = positions[piece];
                        int withoutPiece = occupied ^ shape.masks()[position];
                        int[] limits = shape.limits()[position];
                        for (int direction = 0; direction < 4; ++direction) {
                            for (int step = 1; step <= limits[direction]; ++step) {
                                int moved = position + deltas[direction] * step;
                                if ((shape.masks()[moved] & withoutPiece) != 0) {
                                    break;
                                }
                                int[] updated = positions.clone();
                                updated[piece] = moved;
                                Arrays.sort(updated);
                                State next = state;
                                for (int index = 0; index < updated.length; ++index) {
                                    next = setAnchor(
                                            next, shape.startIndex() + index, updated[index]);
                                }
                                if (seen.add(next)) {
                                    queue.addLast(next);
                                }
                            }
                        }
                    }
                }
            }
            return seen.size();
        }
    }

    public static void main(String[] args) {
        Puzzle example = new Puzzle(
                4,
                3,
                new int[][][] {
                    {{0, 0}, {1, 0}, {0, 1}},
                    {{0, 0}}
                },
                new int[] {1, 7},
                new int[][] {{0}, {2, 5, 6, 8, 9, 10, 11}});
        assert example.countReachable() == 208;

        Puzzle puzzle = new Puzzle(
                6,
                5,
                new int[][][] {
                    {{0, 0}, {0, 1}, {1, 0}},
                    {{0, 1}, {1, 0}, {1, 1}},
                    {{0, 0}, {0, 1}},
                    {{0, 0}},
                    {{0, 0}, {1, 0}, {0, 1}, {1, 1}},
                    {{0, 0}, {1, 0}}
                },
                new int[] {2, 2, 2, 6, 1, 1},
                new int[][] {
                    {1, 4},
                    {2, 22},
                    {11, 16},
                    {12, 13, 18, 19, 24, 25},
                    {14},
                    {26}
                });
        System.out.println(puzzle.countReachable());
    }
}
