import math


def get_summe(n: int) -> int:
    return (n + 1) * n // 2


def get_n(q: int) -> int:
    n = math.ceil(math.sqrt(0.25 + 2 * q) - 0.5)
    return n


def get_char(seed: str, pos: int):
    while pos > len(seed):
        q = pos - len(seed)
        n = get_n(q)
        k = q - get_summe(n - 1)
        pos = 2 * n - k
    return seed[pos - 1]


def solve(seed: str, start: int, length: int):
    return "".join([get_char(seed, pos) for pos in range(start, start + length)])


if __name__ == '__main__':
    assert solve('abcde', 60, 8) == "dceacbed"
    print(solve('krtmwjgn', 1268, 16))

    assert solve('abcde', 60 + 100000000000000, 8) == "edebcaac"
    print(solve('krtmwjgn', 1268 + 100000000000000, 16))
