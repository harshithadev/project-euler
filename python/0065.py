"""
Project Euler Problem 65: Convergents of e
https://projecteuler.net/problem=65

Find the sum of digits in the numerator of the 100th convergent of the
continued fraction for e = [2; 1, 2, 1, 1, 4, 1, 1, 6, ...].

Answer: 272
"""


def e_convergent_numerator_digit_sum(terms: int) -> int:
    def e_term(k: int) -> int:  # 1-based continued-fraction terms after the 2
        return 2 * (k // 3 + 1) if k % 3 == 2 else 1

    # standard convergent recurrence h_k = a_k h_{k-1} + h_{k-2}
    h_prev, h = 1, 2
    for k in range(1, terms):
        h_prev, h = h, e_term(k) * h + h_prev
    return sum(map(int, str(h)))


if __name__ == "__main__":
    print(e_convergent_numerator_digit_sum(100))
