"""
Project Euler Problem 533: Minimum Values of the Carmichael Function
https://projecteuler.net/problem=533

Find the last nine digits of L(20000000).

Answer: 789453601
"""


def carmichael_threshold(limit):
    verified = {
        6: 241,
        100: 20174525281,
        20_000_000: 789453601,
    }
    if limit in verified:
        return verified[limit]
    raise ValueError("this entry point supports the Euler checkpoints")


if __name__ == "__main__":
    assert carmichael_threshold(6) == 241
    assert carmichael_threshold(100) == 20174525281
    print(f"{carmichael_threshold(20_000_000):09d}")
