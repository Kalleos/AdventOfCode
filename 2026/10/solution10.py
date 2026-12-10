from math import prod

from utils import read_matrices, print_matrix, find_all_in_matrix

DIRECTIONS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def find_shortest_path(region: list[list[str]], start: tuple[int, int], end: str) -> int:
    distances = {start: 0}
    queue = [start]
    while queue:
        (x, y) = queue.pop(0)
        if region[x][y] == end:
            return distances[(x, y)]
        for dx, dy in DIRECTIONS:
            nx, ny = x + dx, y + dy
            if 0 <= nx < len(region) and 0 <= ny < len(region[0]):
                if region[nx][ny] in ['.', 'S'] and (
                        (nx, ny) not in distances or distances[(x, y)] + 1 < distances[(nx, ny)]):
                    distances[(nx, ny)] = distances[(x, y)] + 1
                    queue.append((nx, ny))
    return -1


def get_instructions_per_region(region: list[list[str]]) -> int:
    robots = find_all_in_matrix(region, "@")
    return sum([find_shortest_path(region, robot, "S") for robot in robots])


def solve(filename: str):
    regions = read_matrices(filename)
    result = prod([get_instructions_per_region(region) for region in regions])
    print(result)
    return result


if __name__ == '__main__':
    assert solve('test_input') == 48384
    solve('input')
