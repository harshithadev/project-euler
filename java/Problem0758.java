/*
Project Euler Problem 758: Buckets of Water
https://projecteuler.net/problem=758

Answer: 331196954

Reduces Euclid's algorithm on Mersenne numbers to Euclid's algorithm on their
exponents, then evaluates the penultimate continued-fraction convergent modulo p.
*/

import java.util.ArrayList;
import java.util.List;

public class Problem0758 {
    private static final long MODULUS = 1_000_000_007L;

    private static long modPow(long base, long exponent) {
        long result = 1;
        base %= MODULUS;
        while (exponent > 0) {
            if ((exponent & 1L) != 0) {
                result = result * base % MODULUS;
            }
            base = base * base % MODULUS;
            exponent >>= 1;
        }
        return result;
    }

    private static long geometricSum(long ratio, long terms) {
        ratio %= MODULUS;
        if (ratio == 1) {
            return terms % MODULUS;
        }
        long numerator = (modPow(ratio, terms) - 1 + MODULUS) % MODULUS;
        return numerator * modPow((ratio - 1 + MODULUS) % MODULUS, MODULUS - 2)
                % MODULUS;
    }

    private static List<Long> continuedFraction(long smallExponent, long largeExponent) {
        List<Long> terms = new ArrayList<>();
        long high = largeExponent;
        long low = smallExponent;
        while (true) {
            long quotient = high / low;
            long remainder = high % low;
            long ratio = modPow(2, low);
            long shift = modPow(2, remainder);
            terms.add(shift * geometricSum(ratio, quotient) % MODULUS);
            if (remainder == 0) {
                return terms;
            }
            high = low;
            low = remainder;
        }
    }

    private static long pourings(long smallExponent, long largeExponent) {
        List<Long> terms = continuedFraction(smallExponent, largeExponent);
        long pMinusTwo = 0;
        long pMinusOne = 1;
        long qMinusTwo = 1;
        long qMinusOne = 0;
        long previousP = 0;
        long previousQ = 0;
        for (long term : terms) {
            previousP = pMinusOne;
            previousQ = qMinusOne;
            long p = (term * pMinusOne + pMinusTwo) % MODULUS;
            long q = (term * qMinusOne + qMinusTwo) % MODULUS;
            pMinusTwo = pMinusOne;
            pMinusOne = p;
            qMinusTwo = qMinusOne;
            qMinusOne = q;
        }
        long penultimateP = terms.size() == 1 ? pMinusOne : previousP;
        long penultimateQ = terms.size() == 1 ? qMinusOne : previousQ;
        return (2 * ((penultimateP + penultimateQ) % MODULUS) - 2 + MODULUS)
                % MODULUS;
    }

    private static List<Integer> primesBelow(int limit) {
        boolean[] composite = new boolean[limit];
        List<Integer> primes = new ArrayList<>();
        for (int value = 2; value < limit; ++value) {
            if (!composite[value]) {
                primes.add(value);
                if ((long) value * value < limit) {
                    for (int multiple = value * value; multiple < limit; multiple += value) {
                        composite[multiple] = true;
                    }
                }
            }
        }
        return primes;
    }

    private static long fifthPower(int value) {
        long square = (long) value * value;
        return square * square * value;
    }

    private static long solve() {
        List<Integer> primes = primesBelow(1000);
        long result = 0;
        for (int i = 0; i < primes.size(); ++i) {
            long first = fifthPower(primes.get(i));
            for (int j = i + 1; j < primes.size(); ++j) {
                result += pourings(first, fifthPower(primes.get(j)));
                result %= MODULUS;
            }
        }
        return result;
    }

    public static void main(String[] args) {
        System.out.println(solve());
    }
}
