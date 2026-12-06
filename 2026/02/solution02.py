from collections import Counter

ROYGBV = "roygbv"


def parse_input(filename: str) -> str:
    lines = []
    with open(filename) as file:
        lines = file.read().splitlines()
    return lines[0]


def program_dist(program: str) -> int:
    wps = {c: idx for (idx, c) in enumerate(list(ROYGBV))}
    n = len(wps)
    wpc = "r"
    result = 0
    for wp in program:
        dist = (wps[wp] - wps[wpc]) % n
        dist = n if dist == 0 else dist
        result += dist
        wpc = wp
    return result


def rearrange_program(program: str) -> str:
    cnt = Counter(program)
    result = ""
    for i in range(0, -len(ROYGBV), -1):
        wp = ROYGBV[i]
        result += cnt[wp] * wp
    return result


def solve(filename: str):
    program = parse_input(filename)
    result1 = program_dist(program)
    print(result1)
    result2 = program_dist(rearrange_program(program))
    print(result2)
    return result1, result2


if __name__ == '__main__':
    assert solve('test_input') == (16, 25)
    solve('input')
