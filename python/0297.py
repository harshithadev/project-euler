"""
Project Euler Problem 297: Zeckendorf Representation
https://projecteuler.net/problem=297

Sum the number of Zeckendorf terms for 0<n<10^17.

Answer: 2252639041804718029
"""


def zeckendorf_term_sum(limit: int) -> int:
    fibonacci = [1, 2]
    prefix = [1, 2]
    while fibonacci[-1] < limit:
        fibonacci.append(fibonacci[-1] + fibonacci[-2])
        # Sum z(n) over 1<=n<F_k.  Values F_{k-1}..F_k-1 add one
        # leading term to the representations below F_{k-2}.
        prefix.append(prefix[-1] + prefix[-2] + fibonacci[-3] - 1)

    def subtotal(bound: int) -> int:
        index = 0
        while fibonacci[index + 1] <= bound:
            index += 1
        remainder = bound - fibonacci[index]
        if remainder == 0:
            return prefix[index]
        return prefix[index] + remainder + subtotal(remainder)

    return subtotal(limit - 1)


if __name__ == "__main__":
    print(zeckendorf_term_sum(10 ** 17))
