def get_add_op(n: int, gt: int | None, ls: int | None):
    def op(acc: int, reverse: bool = False):
        if reverse:
            results = []
            prev_acc = acc - n
            if (not gt or prev_acc > gt) and (not ls or prev_acc < ls):
                results.append(prev_acc)
            if (gt and acc <= gt) or (ls and acc >= ls):
                results.append(acc)
            return results

        if (not gt or acc > gt) and (not ls or acc < ls):
            return acc + n
        return acc

    return op


def get_sub_op(n: int, gt: int | None, ls: int | None):
    def op(acc: int, reverse: bool = False):
        if reverse:
            results = []
            prev_acc = n - acc
            if (not gt or prev_acc > gt) and (not ls or prev_acc < ls):
                results.append(prev_acc)
            if (gt and acc <= gt) or (ls and acc >= ls):
                results.append(acc)
            return results

        if (not gt or acc > gt) and (not ls or acc < ls):
            return n - acc
        return acc

    return op


def parse_line(line: str):
    splitted = line.split(" ")
    gt = None
    ls = None
    if len(splitted) > 5:
        if splitted[7] == '>':
            gt = int(splitted[8])
        if splitted[7] == '<':
            ls = int(splitted[8])
    if splitted[3] == '+':
        n = int(splitted[4])
        return get_add_op(n, gt, ls)
    if splitted[3] == '-':
        n = int(splitted[2])
        return get_sub_op(n, gt, ls)


def parse_input(filename: str):
    with open(filename) as file:
        return [parse_line(line) for line in file.read().splitlines()]


def calc(ops, a):
    acc = [a]
    for op in ops:
        acc.append(op(acc[-1]))
    print(acc)
    return acc[-1]


def calc_reverse(ops, a):
    acc = {a}
    n = 1
    for op in reversed(ops):
        print(f"{n}: {len(acc)}")
        n += 1
        next_acc = []
        for a in acc:
            next_acc.extend(op(a, reverse=True))
        acc = set(next_acc)
    return acc


def solve(filename: str):
    ops = parse_input(filename)
    res = [412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447, 448, 449, 450, 455, 456, 459, 460, 463,
           464, 469, 470, 471, 472, 477, 478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507]
    for a in res:
        calc(ops, a)

    result1 = calc(ops, 2026)
    print(result1)
    result2 = len(calc_reverse(ops, 2026))
    print(result2)
    return result1, result2


if __name__ == '__main__':
    assert solve('test_input') == (3545, 40)
    # solve('input')
