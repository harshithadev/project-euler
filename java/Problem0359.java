/*
Project Euler Problem 359: Hilbert's New Hotel
https://projecteuler.net/problem=359

Answer: 40632119
*/

public class Problem0359 {
    private static final long MOD = 100_000_000L;

    private static long multiplyMod(long left, long right) {
        return (left % MOD) * (right % MOD) % MOD;
    }

    static long occupant(long floor, long room) {
        long result = multiplyMod((floor + 1) / 2, floor);
        if (floor > 1 && (floor & 1) != 0)
            result = (result - (floor + 1) / 2) % MOD;

        long evenIncrement = (floor & 1) == 0 ? 2 * floor + 1 : 1;
        long oddIncrement = (floor & 1) != 0 ? 2 * floor : 2;
        if (floor == 1) {
            evenIncrement = 2;
            oddIncrement = 3;
        }

        long evenRooms = room / 2;
        long oddRooms = (room - 1) / 2;
        result += multiplyMod(evenRooms, evenIncrement - 2);
        result += multiplyMod(evenRooms, evenRooms + 1);
        result += multiplyMod(oddRooms, oddIncrement - 2);
        result += multiplyMod(oddRooms, oddRooms + 1);
        result %= MOD;
        return result < 0 ? result + MOD : result;
    }

    static long hotelSum() {
        long number = 1;
        for (int i = 0; i < 27; i++)
            number *= 2;
        for (int i = 0; i < 12; i++)
            number *= 3;

        long total = 0;
        long powerTwo = 1;
        for (int twoExponent = 0; twoExponent <= 27; twoExponent++) {
            long powerThree = 1;
            for (int threeExponent = 0; threeExponent <= 12; threeExponent++) {
                long floor = powerTwo * powerThree;
                total = (total + occupant(floor, number / floor)) % MOD;
                powerThree *= 3;
            }
            powerTwo *= 2;
        }
        return total;
    }

    public static void main(String[] args) {
        System.out.println(hotelSum());
    }
}
