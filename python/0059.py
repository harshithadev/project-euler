"""
Project Euler Problem 59: XOR Decryption
https://projecteuler.net/problem=59

The cipher file was XOR-encrypted with a three-letter lowercase key. Decrypt
it and find the sum of the ASCII values of the plaintext.

Answer: 129448
"""
from itertools import cycle
from pathlib import Path

CIPHER_FILE = Path(__file__).resolve().parent.parent / "data" / "0059_cipher.txt"


def decrypted_ascii_sum() -> int:
    """Pick each key byte independently: the most common byte in each of the
    three interleaved streams must decrypt to a space (frequency analysis),
    no need to brute-force 26^3 keys."""
    data = [int(x) for x in CIPHER_FILE.read_text().strip().split(",")]
    key = []
    for offset in range(3):
        stream = data[offset::3]
        most_common = max(set(stream), key=stream.count)
        key.append(most_common ^ ord(" "))
    return sum(byte ^ k for byte, k in zip(data, cycle(key)))


if __name__ == "__main__":
    print(decrypted_ascii_sum())
