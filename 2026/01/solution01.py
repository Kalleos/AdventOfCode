import math
from collections import Counter


def parse_input(filename: str) -> list[int]:
    with open(filename) as file:
        return [int(line) for line in file.read().splitlines()]


def solve(filename: str) -> tuple[int, int]:
    ids = parse_input(filename)
    ranking = [id_ for id_, _ in Counter(ids).most_common()]

    part1 = math.prod(ranking[:3])
    part2 = math.prod(ranking[-3:])

    print(f'{filename}: part 1 = {part1}, part 2 = {part2}')
    return part1, part2


if __name__ == '__main__':
    assert solve('test_input') == (186276, 193050)
    solve('input')
