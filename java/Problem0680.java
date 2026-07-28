/*
Project Euler Problem 680: Yarra Gnisrever
https://projecteuler.net/problem=680

Answer: 563917241

An implicit splay tree stores monotone array segments. Range reversal is lazy,
and at most two new segment nodes are created per operation.
*/

public class Problem0680 {
    private static final class SegmentTree {
        private static final int CAPACITY = 3_000_500;
        private final long n;
        private final long modulus;
        private final int[] parent = new int[CAPACITY];
        private final int[] left = new int[CAPACITY];
        private final int[] right = new int[CAPACITY];
        private final boolean[] reversed = new boolean[CAPACITY];
        private final long[] start = new long[CAPACITY];
        private final long[] end = new long[CAPACITY];
        private final long[] count = new long[CAPACITY];
        private int nextNode = 10;

        SegmentTree(long n, long modulus) {
            this.n = n;
            this.modulus = modulus;
            left[0] = 1;
            count[0] = n + 2;
            parent[1] = 0;
            start[1] = 0;
            end[1] = n - 1;
            left[1] = 2;
            right[1] = 3;
            count[1] = n + 2;
            parent[2] = 1;
            start[2] = -1;
            end[2] = -1;
            count[2] = 1;
            parent[3] = 1;
            start[3] = n;
            end[3] = n;
            count[3] = 1;
        }

        private long segmentLength(int node) {
            return Math.abs(start[node] - end[node]) + 1;
        }

        private void pushDown(int node) {
            if (node == 0 || !reversed[node]) {
                return;
            }
            reversed[node] = false;
            int first = left[node];
            int second = right[node];
            if (first != 0) {
                reversed[first] = !reversed[first];
                long swap = start[first];
                start[first] = end[first];
                end[first] = swap;
            }
            if (second != 0) {
                reversed[second] = !reversed[second];
                long swap = start[second];
                start[second] = end[second];
                end[second] = swap;
            }
            left[node] = second;
            right[node] = first;
        }

        private void update(int node) {
            count[node] = segmentLength(node)
                    + (left[node] == 0 ? 0 : count[left[node]])
                    + (right[node] == 0 ? 0 : count[right[node]]);
        }

        private void rotate(int node, int direction) {
            int oldRoot = parent[node];
            pushDown(oldRoot);
            pushDown(node);
            int moved = direction == 0 ? left[node] : right[node];
            if (direction == 0) {
                right[oldRoot] = moved;
            } else {
                left[oldRoot] = moved;
            }
            if (moved != 0) {
                parent[moved] = oldRoot;
            }

            int grandparent = parent[oldRoot];
            parent[node] = grandparent;
            if (left[grandparent] == oldRoot) {
                left[grandparent] = node;
            } else {
                right[grandparent] = node;
            }
            if (direction == 0) {
                left[node] = oldRoot;
            } else {
                right[node] = oldRoot;
            }
            parent[oldRoot] = node;
            update(oldRoot);
        }

        private void splay(int node, int targetParent) {
            pushDown(node);
            while (parent[node] != targetParent) {
                int oldRoot = parent[node];
                int grandparent = parent[oldRoot];
                if (grandparent == targetParent) {
                    rotate(node, left[oldRoot] == node ? 1 : 0);
                } else if (left[grandparent] == oldRoot) {
                    if (left[oldRoot] == node) {
                        rotate(oldRoot, 1);
                        rotate(node, 1);
                    } else {
                        rotate(node, 0);
                        rotate(node, 1);
                    }
                } else if (right[oldRoot] == node) {
                    rotate(oldRoot, 0);
                    rotate(node, 0);
                } else {
                    rotate(node, 1);
                    rotate(node, 0);
                }
            }
            update(node);
        }

        private long[] find(long key) {
            int node = left[0];
            while (node != 0) {
                pushDown(node);
                long leftSize = left[node] == 0 ? 0 : count[left[node]];
                if (key <= leftSize) {
                    node = left[node];
                } else {
                    key -= leftSize;
                    long middle = segmentLength(node);
                    if (key <= middle) {
                        return new long[] {node, key};
                    }
                    key -= middle;
                    node = right[node];
                }
            }
            return new long[] {0, key};
        }

        private void splitNode(int node, long offset) {
            if (offset <= 1) {
                return;
            }
            splay(node, 0);
            long direction = start[node] <= end[node] ? 1 : -1;
            long oldEnd = end[node];
            end[node] = start[node] + direction * (offset - 2);

            int insertionParent = right[node];
            pushDown(insertionParent);
            while (left[insertionParent] != 0) {
                insertionParent = left[insertionParent];
                pushDown(insertionParent);
            }
            int created = nextNode++;
            parent[created] = insertionParent;
            start[created] = end[node] + direction;
            end[created] = oldEnd;
            count[created] = segmentLength(created);
            left[insertionParent] = created;
            for (int current = insertionParent; current != 0; current = parent[current]) {
                update(current);
            }
        }

        void reverse(long first, long last) {
            if (first > last) {
                long swap = first;
                first = last;
                last = swap;
            }
            long[] boundaries = {first + 2, last + 3};
            for (long boundary : boundaries) {
                long[] found = find(boundary);
                if (found[1] != 1) {
                    splitNode((int) found[0], found[1]);
                }
            }

            int before = (int) find(first + 1)[0];
            splay(before, 0);
            int after = (int) find(last + 3)[0];
            splay(after, before);
            int middle = left[after];
            reversed[middle] = !reversed[middle];
            long swap = start[middle];
            start[middle] = end[middle];
            end[middle] = swap;
        }

        private long multiply(long first, long second) {
            return first * second % modulus;
        }

        private long triangular(long value) {
            long first = value;
            long second = value + 1;
            if ((first & 1L) == 0) {
                first /= 2;
            } else {
                second /= 2;
            }
            return multiply(first % modulus, second % modulus);
        }

        private long squareSum(long value) {
            long first = value;
            long second = value + 1;
            long third = 2 * value + 1;
            if ((first & 1L) == 0) {
                first /= 2;
            } else {
                second /= 2;
            }
            if (first % 3 == 0) {
                first /= 3;
            } else if (second % 3 == 0) {
                second /= 3;
            } else {
                third /= 3;
            }
            return multiply(multiply(first % modulus, second % modulus), third % modulus);
        }

        private long segmentContribution(long first, long last, long index) {
            long delta = Math.abs(first - last);
            long sumIndices = triangular(delta);
            long sumSquares = squareSum(delta);
            long length = (delta + 1) % modulus;
            long result = multiply(multiply(index % modulus, first % modulus), length);
            if (first <= last) {
                result = (result
                                + multiply((index + first) % modulus, sumIndices)
                                + sumSquares)
                        % modulus;
            } else {
                result = (result
                                + multiply(
                                        Math.floorMod(first - index, modulus), sumIndices)
                                - sumSquares
                                + modulus)
                        % modulus;
            }
            return result;
        }

        long weightedSum() {
            long result = 0;
            long index = -1;
            int[] stack = new int[nextNode];
            int size = 0;
            int node = left[0];
            while (node != 0 || size > 0) {
                while (node != 0) {
                    pushDown(node);
                    stack[size++] = node;
                    node = left[node];
                }
                node = stack[--size];
                long length = segmentLength(node);
                if (index >= 0 && index + length <= n) {
                    result = (result + segmentContribution(start[node], end[node], index))
                            % modulus;
                }
                index += length;
                node = right[node];
            }
            return result;
        }
    }

    private static long compute(long n, int reversals, long modulus) {
        SegmentTree tree = new SegmentTree(n, modulus);
        long first = 1 % n;
        long second = 1 % n;
        for (int operation = 0; operation < reversals; ++operation) {
            if (first != second) {
                tree.reverse(first, second);
            }
            long nextFirst = first >= n - second ? first - (n - second) : first + second;
            long nextSecond =
                    second >= n - nextFirst ? second - (n - nextFirst) : second + nextFirst;
            first = nextFirst;
            second = nextSecond;
        }
        return tree.weightedSum();
    }

    private static long brute(int n, int reversals) {
        long[] values = new long[n];
        for (int index = 0; index < n; ++index) {
            values[index] = index;
        }
        int first = 1 % n;
        int second = 1 % n;
        for (int operation = 0; operation < reversals; ++operation) {
            int left = Math.min(first, second);
            int right = Math.max(first, second);
            while (left < right) {
                long swap = values[left];
                values[left++] = values[right];
                values[right--] = swap;
            }
            int nextFirst = (first + second) % n;
            int nextSecond = (second + nextFirst) % n;
            first = nextFirst;
            second = nextSecond;
        }
        long result = 0;
        for (int index = 0; index < n; ++index) {
            result += (long) index * values[index];
        }
        return result;
    }

    public static void main(String[] args) {
        assert brute(5, 4) == 27;
        assert brute(100, 100) == 246_597;
        assert brute(10_000, 10_000) == 249_275_481_640L;
        assert compute(5, 4, 1_000_000_000L) == 27;
        assert compute(100, 100, 1_000_000_000L) == 246_597;
        assert compute(10_000, 10_000, 1_000_000_000L) == 275_481_640;
        System.out.println(compute(
                1_000_000_000_000_000_000L, 1_000_000, 1_000_000_000L));
    }
}
