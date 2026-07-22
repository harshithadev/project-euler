"""
Project Euler Problem 186: Connectedness of a Network
https://projecteuler.net/problem=186

Count successful calls until the Prime Minister's component reaches 99%.

Answer: 2325629
"""
from array import array
from collections.abc import Iterator


def lagged_fibonacci() -> Iterator[int]:
    history = [0] * 55
    for index in range(1, 56):
        value = (100003 - 200003 * index + 300007 * index ** 3) % 1_000_000
        history[index - 1] = value
        yield value
    index = 56
    while True:
        value = (history[(index - 25) % 55] + history[(index - 56) % 55]) % 1_000_000
        history[(index - 1) % 55] = value
        yield value
        index += 1


def successful_calls_to_threshold(
    users: int,
    target_user: int,
    target_component_size: int,
) -> int:
    """Join callers with union-find until the target component is large enough."""
    parent = array("i", range(users))
    sizes = array("i", [1]) * users

    def find(user: int) -> int:
        while parent[user] != user:
            parent[user] = parent[parent[user]]
            user = parent[user]
        return user

    calls = lagged_fibonacci()
    successful = 0
    while sizes[find(target_user)] < target_component_size:
        caller = next(calls)
        called = next(calls)
        if caller == called:
            continue
        successful += 1
        caller_root = find(caller)
        called_root = find(called)
        if caller_root == called_root:
            continue
        if sizes[caller_root] < sizes[called_root]:
            caller_root, called_root = called_root, caller_root
        parent[called_root] = caller_root
        sizes[caller_root] += sizes[called_root]
    return successful


if __name__ == "__main__":
    print(successful_calls_to_threshold(1_000_000, 524287, 990_000))
