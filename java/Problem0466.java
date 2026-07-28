/*
Project Euler Problem 466: Distinct Terms in a Multiplication Table
https://projecteuler.net/problem=466

Answer: 258381958195474745
*/

import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class Problem0466 {
    static long gcd(long left, long right) {
        while (right != 0) {
            long next = left % right;
            left = right;
            right = next;
        }
        return Math.abs(left);
    }

    static int[] forbiddenDivisors(int row, int rows) {
        List<Integer> minimal = new ArrayList<>();
        for (int larger = row + 1; larger <= rows; larger++) {
            int value = (int) (larger / gcd(larger, row));
            boolean redundant = false;
            for (int divisor : minimal) {
                if (value % divisor == 0) {
                    redundant = true;
                    break;
                }
            }
            if (!redundant && !minimal.contains(value))
                minimal.add(value);
        }
        minimal.sort(Integer::compare);
        return minimal.stream().mapToInt(Integer::intValue).toArray();
    }

    static long inclusionExclusion(
            int start,
            long currentLcm,
            long limit,
            int[] divisors,
            Map<String, Long> memo) {
        String key = start + ":" + currentLcm;
        Long cached = memo.get(key);
        if (cached != null)
            return cached;

        long total = 0;
        for (int index = start; index < divisors.length; index++) {
            long divisor = divisors[index];
            long nextLcm = currentLcm / gcd(currentLcm, divisor) * divisor;
            if (nextLcm <= limit) {
                total += limit / nextLcm;
                total -= inclusionExclusion(
                        index + 1, nextLcm, limit, divisors, memo);
            }
        }
        memo.put(key, total);
        return total;
    }

    static long divisibleCount(long limit, int[] divisors) {
        int usable = 0;
        while (usable < divisors.length && divisors[usable] <= limit)
            usable++;
        int[] filtered = Arrays.copyOf(divisors, usable);
        return inclusionExclusion(0, 1, limit, filtered, new HashMap<>());
    }

    static long distinctProducts(int rows, long columns) {
        Map<String, Long> cache = new HashMap<>();
        long total = 0;
        for (int row = 1; row <= rows; row++) {
            int[] forbidden = forbiddenDivisors(row, rows);
            String key = Arrays.toString(forbidden);
            long duplicates = cache.computeIfAbsent(
                    key, unused -> divisibleCount(columns, forbidden));
            total += columns - duplicates;
        }
        return total;
    }

    public static void main(String[] args) {
        assert distinctProducts(3, 4) == 8;
        assert distinctProducts(64, 64) == 1263;
        assert distinctProducts(12, 345) == 1998;
        assert distinctProducts(32, 1_000_000_000_000_000L)
                == 13_826_382_602_124_302L;
        System.out.println(distinctProducts(64, 10_000_000_000_000_000L));
    }
}
