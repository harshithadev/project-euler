/*
Project Euler Problem 667: Moving Pentagon
https://projecteuler.net/problem=667

Answer: 1.5276527928

Optimizes a symmetric equilateral pentagon shape. For each shape a rotation
search and scale bisection test whether the polygon clears the inside corner.
*/

import java.util.Arrays;
import java.util.HashMap;
import java.util.Locale;
import java.util.Map;

public class Problem0667 {
    private static final double GOLDEN = (Math.sqrt(5.0) - 1.0) / 2.0;

    private record Rotation(double[][] points, double minimumY, double maximumX) {}

    private record Objective(double area, double scale) {}

    private static double heron(double a, double b, double c) {
        double semiperimeter = (a + b + c) * 0.5;
        return Math.sqrt(Math.max(
                0.0,
                semiperimeter
                        * (semiperimeter - a)
                        * (semiperimeter - b)
                        * (semiperimeter - c)));
    }

    private static double[][] rotate(double[][] points, double angle) {
        double cosine = Math.cos(angle);
        double sine = Math.sin(angle);
        double[][] result = new double[points.length][2];
        for (int index = 0; index < points.length; ++index) {
            result[index][0] = cosine * points[index][0] - sine * points[index][1];
            result[index][1] = sine * points[index][0] + cosine * points[index][1];
        }
        return result;
    }

    private static double minimumXAbove(double[][] points, double threshold) {
        double minimum = Double.POSITIVE_INFINITY;
        for (int index = 0; index < points.length; ++index) {
            double[] first = points[index];
            double[] second = points[(index + 1) % points.length];
            if (first[1] >= threshold) {
                minimum = Math.min(minimum, first[0]);
            }
            if (second[1] >= threshold) {
                minimum = Math.min(minimum, second[0]);
            }
            double deltaY = second[1] - first[1];
            if (deltaY != 0.0) {
                double parameter = (threshold - first[1]) / deltaY;
                if (parameter >= 0.0 && parameter <= 1.0) {
                    minimum = Math.min(
                            minimum,
                            first[0] + (second[0] - first[0]) * parameter);
                }
            }
        }
        return minimum;
    }

    private static double[][] pentagon(double diagonal) {
        if (diagonal <= 0.5 || diagonal >= 2.0) {
            return null;
        }
        double heightSquared = diagonal * diagonal - 0.25;
        double sideOffsetSquared = 1.0 - diagonal * diagonal / 4.0;
        if (heightSquared <= 0.0 || sideOffsetSquared <= 0.0) {
            return null;
        }
        double height = Math.sqrt(heightSquared);
        double offset = Math.sqrt(sideOffsetSquared);
        double middleX = 0.25;
        double middleY = height * 0.5;
        double perpendicularX = -height / diagonal;
        double perpendicularY = 0.5 / diagonal;
        double bx = middleX + offset * perpendicularX;
        double by = middleY + offset * perpendicularY;
        return new double[][] {
            {0.0, 0.0},
            {bx, by},
            {0.5, height},
            {1.0 - bx, by},
            {1.0, 0.0}
        };
    }

    private static double baseArea(double diagonal) {
        return 2.0 * heron(1.0, 1.0, diagonal)
                + heron(diagonal, diagonal, 1.0);
    }

    private static Rotation rotationData(double[][] points, double angle) {
        double[][] rotated = rotate(points, angle);
        double minimumY = Double.POSITIVE_INFINITY;
        double maximumX = Double.NEGATIVE_INFINITY;
        for (double[] point : rotated) {
            minimumY = Math.min(minimumY, point[1]);
            maximumX = Math.max(maximumX, point[0]);
        }
        return new Rotation(rotated, minimumY, maximumX);
    }

    private static double clearance(Rotation rotation, double scale, double epsilonY) {
        double threshold = rotation.minimumY() + (1.0 + epsilonY) / scale;
        double minimumX = minimumXAbove(rotation.points(), threshold);
        if (Double.isInfinite(minimumX)) {
            return Double.POSITIVE_INFINITY;
        }
        return 1.0 + scale * (minimumX - rotation.maximumX());
    }

    private static double minimumClearance(
            double[][] points,
            Rotation[] rotations,
            double[] angles,
            double scale,
            double epsilonY) {
        double[] values = new double[rotations.length];
        Integer[] indices = new Integer[rotations.length];
        double best = Double.POSITIVE_INFINITY;
        for (int index = 0; index < rotations.length; ++index) {
            values[index] = clearance(rotations[index], scale, epsilonY);
            best = Math.min(best, values[index]);
            indices[index] = index;
        }
        Arrays.sort(indices, (first, second) -> Double.compare(values[first], values[second]));

        for (int candidate = 0; candidate < 3; ++candidate) {
            int index = indices[candidate];
            double left = angles[Math.max(0, index - 1)];
            double right = angles[Math.min(angles.length - 1, index + 1)];
            if (right - left <= 1.0e-15) {
                continue;
            }
            double c = right - (right - left) * GOLDEN;
            double d = left + (right - left) * GOLDEN;
            double fc = clearance(rotationData(points, c), scale, epsilonY);
            double fd = clearance(rotationData(points, d), scale, epsilonY);
            for (int iteration = 0; iteration < 22; ++iteration) {
                if (fc < fd) {
                    right = d;
                    d = c;
                    fd = fc;
                    c = right - (right - left) * GOLDEN;
                    fc = clearance(rotationData(points, c), scale, epsilonY);
                } else {
                    left = c;
                    c = d;
                    fc = fd;
                    d = left + (right - left) * GOLDEN;
                    fd = clearance(rotationData(points, d), scale, epsilonY);
                }
            }
            best = Math.min(best, Math.min(fc, fd));
        }
        return best;
    }

    private static double maximumScale(
            double[][] points, int angleCount, int bisectionIterations, double epsilonY) {
        double[] angles = new double[angleCount];
        Rotation[] rotations = new Rotation[angleCount];
        for (int index = 0; index < angleCount; ++index) {
            angles[index] = Math.PI * 0.5 * index / (angleCount - 1);
            rotations[index] = rotationData(points, angles[index]);
        }

        double low = 0.0;
        double high = 2.0;
        while (minimumClearance(points, rotations, angles, high, epsilonY) >= -1.0e-13) {
            high *= 1.3;
            if (high > 50.0) {
                break;
            }
        }
        for (int iteration = 0; iteration < bisectionIterations; ++iteration) {
            double middle = (low + high) * 0.5;
            if (minimumClearance(points, rotations, angles, middle, epsilonY) >= -1.0e-13) {
                low = middle;
            } else {
                high = middle;
            }
        }
        return low;
    }

    private static Objective objective(double diagonal, int precision) {
        double[][] points = pentagon(diagonal);
        if (points == null) {
            return new Objective(-1.0, 0.0);
        }
        int angles = precision == 0 ? 450 : precision == 1 ? 1400 : 8000;
        int iterations = precision == 0 ? 35 : precision == 1 ? 55 : 75;
        double epsilon = precision == 0 ? 1.0e-12 : precision == 1 ? 1.0e-14 : 1.0e-15;
        double scale = maximumScale(points, angles, iterations, epsilon);
        return new Objective(baseArea(diagonal) * scale * scale, scale);
    }

    private static double goldenMaximum(
            java.util.function.DoubleUnaryOperator function,
            double left,
            double right,
            int iterations) {
        double c = right - (right - left) * GOLDEN;
        double d = left + (right - left) * GOLDEN;
        double fc = function.applyAsDouble(c);
        double fd = function.applyAsDouble(d);
        for (int iteration = 0; iteration < iterations; ++iteration) {
            if (fc > fd) {
                right = d;
                d = c;
                fd = fc;
                c = right - (right - left) * GOLDEN;
                fc = function.applyAsDouble(c);
            } else {
                left = c;
                c = d;
                fc = fd;
                d = left + (right - left) * GOLDEN;
                fd = function.applyAsDouble(d);
            }
        }
        return fc > fd ? c : d;
    }

    private static double solve() {
        double bestDiagonal = 0.0;
        double bestArea = -1.0;
        for (int index = 0; index <= 240; ++index) {
            double diagonal = 0.75 + 0.30 * index / 240;
            double area = objective(diagonal, 0).area();
            if (area > bestArea) {
                bestArea = area;
                bestDiagonal = diagonal;
            }
        }

        Map<Long, Double> cache = new HashMap<>();
        java.util.function.DoubleUnaryOperator middle = value -> {
            double rounded = Math.rint(value * 1.0e15) / 1.0e15;
            long key = Double.doubleToLongBits(rounded);
            return cache.computeIfAbsent(key, unused -> objective(value, 1).area());
        };
        double first = goldenMaximum(middle, bestDiagonal - 0.02, bestDiagonal + 0.02, 26);
        double second = goldenMaximum(middle, first - 0.002, first + 0.002, 35);
        return objective(second, 2).area();
    }

    public static void main(String[] args) {
        double[][] test = pentagon(0.9);
        assert test != null;
        for (int index = 0; index < test.length; ++index) {
            double dx = test[(index + 1) % test.length][0] - test[index][0];
            double dy = test[(index + 1) % test.length][1] - test[index][1];
            assert Math.abs(Math.hypot(dx, dy) - 1.0) < 1.0e-9;
        }
        System.out.printf(Locale.ROOT, "%.10f%n", solve());
    }
}
