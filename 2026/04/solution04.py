def parse_input(filename: str) -> list[str]:
    lines = []
    with open(filename) as file:
        lines = file.read().splitlines()
    return lines


def get_instructions(barcode: str) -> list[str]:
    for n in range(1, len(barcode) + 1):
        instructions = list(n * "?")
        is_valid = True
        for k in range(len(barcode)):
            if barcode[k] == "?" or instructions[k % n] == barcode[k]:
                continue
            if instructions[k % n] == "?":
                instructions[k % n] = barcode[k]
                continue
            if instructions[k % n] != barcode[k]:
                is_valid = False
                break

        if is_valid:
            return instructions
    raise Exception("Kann nicht vorkommen: %s", barcode)


def solve(filename: str):
    data = parse_input(filename)

    result = sum([len(get_instructions(barcode)) for barcode in data])

    print(result)
    return result


def solve2(filename: str):
    data = parse_input(filename)
    barcode = "".join(data)

    result = len(get_instructions(barcode))

    print(result)
    return result


if __name__ == '__main__':
    assert solve('test_input') == 16
    assert solve2('test_input2') == 16
    solve('input')
    solve2('input')
