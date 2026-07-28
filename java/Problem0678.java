/*
Project Euler Problem 678: Fermat-like Equations
https://projecteuler.net/problem=678

Answer: 1986065

Enumerates every perfect power c^f with f >= 3, then counts representations
as sums of two equal powers separately for e=2, e=3, e=4, and e>=5.
*/

import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class Problem0678 {
    private static final class PowerData {
        int multiplicity;
        final int base;
        final int exponent;
        boolean exponentAtLeastFive;

        PowerData(int base, int exponent) {
            this.base = base;
            this.exponent = exponent;
            multiplicity = 1;
            exponentAtLeastFive = exponent >= 5;
        }
    }

    private static boolean powerAtMost(long base, int exponent, long limit) {
        long result = 1;
        for (int index = 0; index < exponent; ++index) {
            if (result > limit / base) {
                return false;
            }
            result *= base;
        }
        return true;
    }

    private static long power(long base, int exponent) {
        long result = 1;
        for (int index = 0; index < exponent; ++index) {
            result *= base;
        }
        return result;
    }

    private static long integerRoot(long value, int exponent) {
        if (value < 2) {
            return value;
        }
        long root = Math.max(1, (long) Math.pow(value, 1.0 / exponent));
        while (powerAtMost(root + 1, exponent, value)) {
            ++root;
        }
        while (!powerAtMost(root, exponent, value)) {
            --root;
        }
        return root;
    }

    private static int[] smallestPrimeFactors(int limit) {
        int[] spf = new int[limit + 1];
        for (int value = 0; value <= limit; ++value) {
            spf[value] = value;
        }
        for (int prime = 2; (long) prime * prime <= limit; ++prime) {
            if (spf[prime] == prime) {
                for (int multiple = prime * prime; multiple <= limit; multiple += prime) {
                    if (spf[multiple] == multiple) {
                        spf[multiple] = prime;
                    }
                }
            }
        }
        return spf;
    }

    private static Map<Long, PowerData> perfectPowers(long limit) {
        int initialCapacity = limit >= 1_000_000_000_000L ? 1_400_000 : 16;
        Map<Long, PowerData> result = new HashMap<>(initialCapacity);
        for (int exponent = 3; exponent <= 60; ++exponent) {
            int maximumBase = (int) integerRoot(limit, exponent);
            if (maximumBase < 2) {
                break;
            }
            for (int base = 2; base <= maximumBase; ++base) {
                long value = power(base, exponent);
                PowerData data = result.get(value);
                if (data == null) {
                    result.put(value, new PowerData(base, exponent));
                } else {
                    ++data.multiplicity;
                    if (exponent >= 5) {
                        data.exponentAtLeastFive = true;
                    }
                }
            }
        }
        return result;
    }

    private static int factor(
            int value, int[] spf, int[] primes, int[] exponents, int exponentMultiplier) {
        int count = 0;
        while (value > 1) {
            int prime = spf[value];
            int exponent = 0;
            while (value % prime == 0) {
                value /= prime;
                ++exponent;
            }
            primes[count] = prime;
            exponents[count] = exponent * exponentMultiplier;
            ++count;
        }
        return count;
    }

    private static long countSquares(Map<Long, PowerData> powers, int[] spf) {
        long total = 0;
        int[] primes = new int[10];
        int[] exponents = new int[10];
        for (Map.Entry<Long, PowerData> entry : powers.entrySet()) {
            long value = entry.getKey();
            PowerData data = entry.getValue();
            int factorCount =
                    factor(data.base, spf, primes, exponents, data.exponent);
            long product = 1;
            boolean possible = true;
            for (int index = 0; index < factorCount; ++index) {
                if ((primes[index] & 3) == 3 && (exponents[index] & 1) != 0) {
                    possible = false;
                    break;
                }
                if ((primes[index] & 3) == 1) {
                    product *= exponents[index] + 1L;
                }
            }
            if (!possible) {
                continue;
            }
            long representations = 4 * product;
            long root = integerRoot(value, 2);
            long axes = root * root == value ? 4 : 0;
            long diagonals = 0;
            if ((value & 1L) == 0) {
                long half = value / 2;
                long diagonalRoot = integerRoot(half, 2);
                if (diagonalRoot * diagonalRoot == half) {
                    diagonals = 4;
                }
            }
            total += (representations - axes - diagonals) / 8 * data.multiplicity;
        }
        return total;
    }

    private static void divisors(
            int position,
            long current,
            long limit,
            int[] primes,
            int[] exponents,
            int factorCount,
            List<Long> output) {
        if (position == factorCount) {
            output.add(current);
            return;
        }
        long primePower = 1;
        for (int exponent = 0; exponent <= exponents[position]; ++exponent) {
            if (current > limit / primePower) {
                break;
            }
            divisors(
                    position + 1,
                    current * primePower,
                    limit,
                    primes,
                    exponents,
                    factorCount,
                    output);
            if (exponent < exponents[position]) {
                if (primePower > limit / primes[position]) {
                    break;
                }
                primePower *= primes[position];
            }
        }
    }

    private static int sumsOfTwoCubes(
            long value, int[] primes, int[] exponents, int factorCount) {
        long limit = 2 * integerRoot(value, 3);
        List<Long> possibleSums = new ArrayList<>();
        divisors(0, 1, limit, primes, exponents, factorCount, possibleSums);
        int count = 0;
        for (long sum : possibleSums) {
            long quotient = value / sum;
            long square = sum * sum;
            long difference = square - quotient;
            if (difference <= 0 || difference % 3 != 0) {
                continue;
            }
            long numerator = 4 * quotient - square;
            if (numerator <= 0 || numerator % 3 != 0) {
                continue;
            }
            long discriminant = numerator / 3;
            long root = integerRoot(discriminant, 2);
            if (root * root != discriminant || ((sum - root) & 1L) != 0) {
                continue;
            }
            long first = (sum - root) / 2;
            long second = (sum + root) / 2;
            if (first > 0
                    && first < second
                    && power(first, 3) + power(second, 3) == value) {
                ++count;
            }
        }
        return count;
    }

    private static long countCubes(Map<Long, PowerData> powers, int[] spf) {
        long total = 0;
        int[] primes = new int[10];
        int[] exponents = new int[10];
        for (Map.Entry<Long, PowerData> entry : powers.entrySet()) {
            long value = entry.getKey();
            long cubeRoot = integerRoot(value, 3);
            if (power(cubeRoot, 3) == value) {
                continue;
            }
            PowerData data = entry.getValue();
            int factorCount =
                    factor(data.base, spf, primes, exponents, data.exponent);
            int count = sumsOfTwoCubes(value, primes, exponents, factorCount);
            total += (long) count * data.multiplicity;
        }
        return total;
    }

    private static long countFourthPowersWithHighExponent(
            long limit, Map<Long, PowerData> powers, long[] fourthPowers) {
        Map<Long, Integer> baseByFourthPower = new HashMap<>();
        for (int base = 1; base < fourthPowers.length; ++base) {
            baseByFourthPower.put(fourthPowers[base], base);
        }
        long total = 0;
        for (Map.Entry<Long, PowerData> entry : powers.entrySet()) {
            PowerData data = entry.getValue();
            if (!data.exponentAtLeastFive) {
                continue;
            }
            long value = entry.getKey();
            long fourthRoot = integerRoot(value, 4);
            if (power(fourthRoot, 4) == value) {
                continue;
            }
            int maximumFirst = (int) integerRoot(value - 1, 4);
            int count = 0;
            for (int first = 1; first <= maximumFirst; ++first) {
                Integer second = baseByFourthPower.get(value - fourthPowers[first]);
                if (second != null && second > first) {
                    ++count;
                }
            }
            total += (long) count * data.multiplicity;
        }
        return total;
    }

    private static long countCubeFourthPowers(
            long limit, Map<Long, PowerData> powers, long[] fourthPowers) {
        int maximum = fourthPowers.length - 1;
        int modulus = 8645;
        boolean[] cubeResidue = new boolean[modulus];
        for (int value = 0; value < modulus; ++value) {
            cubeResidue[(int) ((long) value * value % modulus * value % modulus)] = true;
        }

        @SuppressWarnings("unchecked")
        List<Integer>[] byResidue = (List<Integer>[]) new List<?>[modulus];
        boolean[] presentResidue = new boolean[modulus];
        int[] residues = new int[maximum + 1];
        for (int base = 1; base <= maximum; ++base) {
            int residue = (int) (fourthPowers[base] % modulus);
            residues[base] = residue;
            if (byResidue[residue] == null) {
                byResidue[residue] = new ArrayList<>();
            }
            byResidue[residue].add(base);
            presentResidue[residue] = true;
        }

        int[][] candidates = new int[modulus][];
        for (int firstBase = 1; firstBase <= maximum; ++firstBase) {
            int firstResidue = residues[firstBase];
            if (candidates[firstResidue] != null) {
                continue;
            }
            int size = 0;
            for (int secondResidue = 0; secondResidue < modulus; ++secondResidue) {
                if (presentResidue[secondResidue]
                        && cubeResidue[(firstResidue + secondResidue) % modulus]) {
                    size += byResidue[secondResidue].size();
                }
            }
            int[] values = new int[size];
            int index = 0;
            for (int secondResidue = 0; secondResidue < modulus; ++secondResidue) {
                if (presentResidue[secondResidue]
                        && cubeResidue[(firstResidue + secondResidue) % modulus]) {
                    for (int base : byResidue[secondResidue]) {
                        values[index++] = base;
                    }
                }
            }
            candidates[firstResidue] = values;
        }

        long total = 0;
        for (int first = 1; first < maximum; ++first) {
            for (int second : candidates[residues[first]]) {
                if (second <= first) {
                    continue;
                }
                long sum = fourthPowers[first] + fourthPowers[second];
                if (sum > limit) {
                    continue;
                }
                long root = integerRoot(sum, 3);
                if (power(root, 3) == sum) {
                    PowerData data = powers.get(sum);
                    if (data != null && !data.exponentAtLeastFive) {
                        total += data.multiplicity;
                    }
                }
            }
        }
        return total;
    }

    private static long countFourthPowers(long limit, Map<Long, PowerData> powers) {
        int maximum = (int) integerRoot(limit, 4);
        long[] fourthPowers = new long[maximum + 1];
        for (int base = 1; base <= maximum; ++base) {
            fourthPowers[base] = power(base, 4);
        }
        return countFourthPowersWithHighExponent(limit, powers, fourthPowers)
                + countCubeFourthPowers(limit, powers, fourthPowers);
    }

    private static long countHigherPowers(long limit, Map<Long, PowerData> powers) {
        long total = 0;
        for (int exponent = 5; exponent <= 60; ++exponent) {
            int maximum = (int) integerRoot(limit, exponent);
            if (maximum < 2) {
                break;
            }
            long[] values = new long[maximum + 1];
            for (int base = 1; base <= maximum; ++base) {
                values[base] = power(base, exponent);
            }
            for (int first = 1; first < maximum; ++first) {
                for (int second = first + 1; second <= maximum; ++second) {
                    long sum = values[first] + values[second];
                    if (sum > limit) {
                        break;
                    }
                    PowerData data = powers.get(sum);
                    if (data != null) {
                        total += data.multiplicity;
                    }
                }
            }
        }
        return total;
    }

    private static long solve(long limit) {
        Map<Long, PowerData> powers = perfectPowers(limit);
        int[] spf = smallestPrimeFactors((int) integerRoot(limit, 3));
        return countSquares(powers, spf)
                + countCubes(powers, spf)
                + countFourthPowers(limit, powers)
                + countHigherPowers(limit, powers);
    }

    public static void main(String[] args) {
        assert solve(1000) == 7;
        assert solve(100_000) == 53;
        assert solve(10_000_000) == 287;
        System.out.println(solve(1_000_000_000_000_000_000L));
    }
}
