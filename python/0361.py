"""
Project Euler Problem 361: Subsequence of Thue-Morse Sequence
https://projecteuler.net/problem=361

Find the last nine digits of sum A_(10^k), 1 <= k <= 18.

Answer: 178476944
"""

from functools import lru_cache


MODULUS = 10 ** 9


@lru_cache(None)
def factor_count(length: int) -> int:
    """Number of length-n Thue-Morse factors beginning with one."""
    if length <= 3:
        return (0, 1, 2, 3)[length]
    half = length // 2
    if length % 2:
        return 2 * factor_count(half + 1)
    return factor_count(half) + factor_count(half + 1)


@lru_cache(None)
def factor_count_prefix(length: int) -> int:
    if length <= 0:
        return 0
    if length <= 3:
        return (0, 1, 3, 6)[length]
    half = length // 2
    if length % 2:
        return (
            factor_count_prefix(2 * half)
            + 2 * factor_count(half + 1)
        )
    return (
        3 * factor_count_prefix(half)
        + factor_count_prefix(half + 1) - 4
    )


def length_at_index(index: int) -> int:
    high = 1
    while factor_count_prefix(high) < index:
        high *= 2
    low = 1
    while low < high:
        middle = (low + high) // 2
        if factor_count_prefix(middle) >= index:
            high = middle
        else:
            low = middle + 1
    return low


class Word:
    __slots__ = ("kind", "child", "length", "literal")

    def __init__(self, kind: str, child: "Word | None",
                 length: int, literal: str = "") -> None:
        self.kind = kind
        self.child = child
        self.length = length
        self.literal = literal


EMPTY = Word("literal", None, 0)


def literal(value: str) -> Word:
    return Word("literal", None, len(value), value)


def complement(child: Word) -> Word:
    return child if child.length == 0 else Word(
        "complement", child, child.length
    )


first_cache: dict[Word, int] = {}
last_cache: dict[Word, int] = {}
drop_first_cache: dict[Word, Word] = {}
drop_last_cache: dict[Word, Word] = {}


def first_bit(word: Word) -> int:
    if word in first_cache:
        return first_cache[word]
    if word.kind == "literal":
        result = int(word.literal[0])
    elif word.kind == "complement":
        result = 1 - first_bit(word.child)
    elif word.kind == "even":
        result = first_bit(word.child)
    else:
        result = 1 - first_bit(word.child)
    first_cache[word] = result
    return result


def last_bit(word: Word) -> int:
    if word in last_cache:
        return last_cache[word]
    if word.kind == "literal":
        result = int(word.literal[-1])
    elif word.kind == "complement":
        result = 1 - last_bit(word.child)
    elif word.kind == "even":
        child_last = last_bit(word.child)
        result = (
            1 - child_last if word.length % 2 == 0
            else child_last
        )
    else:
        child_last = last_bit(word.child)
        result = (
            child_last if word.length % 2 == 0
            else 1 - child_last
        )
    last_cache[word] = result
    return result


def drop_first(word: Word) -> Word:
    if word.length <= 1:
        return EMPTY
    if word in drop_first_cache:
        return drop_first_cache[word]
    if word.kind == "literal":
        result = literal(word.literal[1:])
    elif word.kind == "complement":
        result = complement(drop_first(word.child))
    elif word.kind == "even":
        result = Word("odd", word.child, word.length - 1)
    else:
        result = Word(
            "even", drop_first(word.child), word.length - 1
        )
    drop_first_cache[word] = result
    return result


def drop_last(word: Word) -> Word:
    if word.length <= 1:
        return EMPTY
    if word in drop_last_cache:
        return drop_last_cache[word]
    if word.kind == "literal":
        result = literal(word.literal[:-1])
    elif word.kind == "complement":
        result = complement(drop_last(word.child))
    elif word.kind == "even":
        child = (
            word.child if word.length % 2 == 0
            else drop_last(word.child)
        )
        result = Word("even", child, word.length - 1)
    else:
        child = (
            drop_last(word.child) if word.length % 2 == 0
            else word.child
        )
        result = Word("odd", child, word.length - 1)
    drop_last_cache[word] = result
    return result


def recursion_depth(length: int) -> int:
    depth = 0
    while length > 3:
        length = length // 2 + 1
        depth += 1
    return depth


MAX_DEPTH = max(
    recursion_depth(length_at_index(10 ** exponent))
    for exponent in range(1, 19)
) + 2
BASES = [
    pow(2, 1 << level, MODULUS)
    for level in range(MAX_DEPTH + 2)
]


@lru_cache(None)
def geometric_sum(base: int, count: int) -> int:
    if count == 0:
        return 0
    if count == 1:
        return 1
    if count % 2:
        return (
            geometric_sum(base, count - 1)
            + pow(base, count - 1, MODULUS)
        ) % MODULUS
    half = geometric_sum(base, count // 2)
    return (
        half * (1 + pow(base, count // 2, MODULUS))
    ) % MODULUS


evaluation_cache: dict[Word, list[int]] = {}
morphism_cache: dict[Word, list[int]] = {}


def evaluations(word: Word) -> list[int]:
    cached = evaluation_cache.get(word)
    if cached is not None:
        return cached
    levels = MAX_DEPTH + 2
    if word.length == 0:
        result = [0] * levels
    elif word.kind == "literal":
        result = []
        for level in range(levels):
            value = 0
            for bit in word.literal:
                value = (
                    value * BASES[level] + (bit == "1")
                ) % MODULUS
            result.append(value)
    elif word.kind == "complement":
        child = evaluations(word.child)
        result = [
            (
                geometric_sum(BASES[level], word.length)
                - child[level]
            ) % MODULUS
            for level in range(levels)
        ]
    elif word.kind == "even":
        if word.length % 2 == 0:
            child = evaluations(word.child)
            result = [
                (
                    (BASES[level] - 1) * child[level + 1]
                    + geometric_sum(
                        BASES[level] ** 2 % MODULUS,
                        word.length // 2,
                    )
                ) % MODULUS
                if level + 1 < levels else 0
                for level in range(levels)
            ]
        else:
            prefix = morphism_evaluations(
                drop_last(word.child)
            )
            final = last_bit(word.child)
            result = [
                (prefix[level] * BASES[level] + final)
                % MODULUS
                for level in range(levels)
            ]
    elif word.length % 2:
        tail = morphism_evaluations(drop_first(word.child))
        initial = 1 - first_bit(word.child)
        half = word.length // 2
        result = [
            (
                initial * pow(
                    BASES[level], 2 * half, MODULUS
                )
                + tail[level]
            ) % MODULUS
            for level in range(levels)
        ]
    else:
        middle = morphism_evaluations(
            drop_last(drop_first(word.child))
        )
        initial = 1 - first_bit(word.child)
        final = last_bit(word.child)
        half = word.length // 2
        result = [
            (
                initial * pow(
                    BASES[level], 2 * half - 1, MODULUS
                )
                + middle[level] * BASES[level]
                + final
            ) % MODULUS
            for level in range(levels)
        ]
    evaluation_cache[word] = result
    return result


def morphism_evaluations(word: Word) -> list[int]:
    cached = morphism_cache.get(word)
    if cached is not None:
        return cached
    base = evaluations(word)
    levels = MAX_DEPTH + 2
    result = [
        (
            (BASES[level] - 1) * base[level + 1]
            + geometric_sum(
                BASES[level] ** 2 % MODULUS, word.length
            )
        ) % MODULUS
        if level + 1 < levels else 0
        for level in range(levels)
    ]
    morphism_cache[word] = result
    return result


SMALL_WORDS = {
    1: ("1",),
    2: ("10", "11"),
    3: ("100", "101", "110"),
}


def ranked_word(length: int, rank: int,
                starting_bit: int = 1) -> Word:
    if starting_bit == 0:
        total = factor_count(length)
        return complement(ranked_word(
            length, total - rank - 1, 1
        ))
    if length <= 3:
        return literal(SMALL_WORDS[length][rank])
    even_child_length = (length + 1) // 2
    even_count = factor_count(even_child_length)
    if rank < even_count:
        return Word(
            "even",
            ranked_word(even_child_length, rank, 1),
            length,
        )
    odd_child_length = length // 2 + 1
    return Word(
        "odd",
        ranked_word(
            odd_child_length, rank - even_count, 0
        ),
        length,
    )


def sequence_value(index: int) -> int:
    if index == 0:
        return 0
    length = length_at_index(index)
    rank = (
        index - 1 - factor_count_prefix(length - 1)
    )
    return evaluations(ranked_word(length, rank))[0]


if __name__ == "__main__":
    print(sum(
        sequence_value(10 ** exponent)
        for exponent in range(1, 19)
    ) % MODULUS)
