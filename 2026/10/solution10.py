import heapq
from collections import deque

from utils import read_matrices, find_all_in_matrix

DIRECTIONS = [(0, 1), (1, 0), (-1, 0), (0, -1)]


def find_shortest_path(region: list[list[str]], start: tuple[int, int], end: str) -> int:
    distances = {start: 0}
    queue = deque([start])
    while queue:
        (x, y) = queue.popleft()
        if region[x][y] == end:
            return distances[(x, y)]
        for dx, dy in DIRECTIONS:
            nx, ny = x + dx, y + dy
            if region[nx][ny] != "#" and (nx, ny) not in distances:
                distances[(nx, ny)] = distances[(x, y)] + 1
                queue.append((nx, ny))
    return -1


def get_weight(individual_distances, robots: tuple) -> int:
    return max([individual_distances[robot] for robot in robots])


def get_individual_distances(region):
    dists = {}
    for i in range(len(region)):
        for j in range(len(region[0])):
            if region[i][j] != '#':
                dists[(i, j)] = find_shortest_path(region, (i, j), "S")
    return dists


def find_shortest_path_2(region: list[list[str]], start: tuple, end: str) -> int:
    distances = {start: 0}
    individual_distances = get_individual_distances(region)
    to_visit = []
    heapq.heappush(to_visit, (get_weight(individual_distances, start), start))
    while len(to_visit) > 0:
        _, robots = heapq.heappop(to_visit)
        if all(region[x][y] == end for x, y in robots):
            return distances[robots]
        for dx, dy in DIRECTIONS:
            next_robots = tuple([(x + dx, y + dy) if region[x + dx][y + dy] != "#" else (x, y) for x, y in robots])
            if next_robots not in distances or distances[robots] + 1 < distances[next_robots]:
                distances[next_robots] = distances[robots] + 1
                heapq.heappush(to_visit,
                               (get_weight(individual_distances, next_robots) + distances[next_robots], next_robots))
    return -1


def solve(filename: str):
    regions = read_matrices(filename)

    result1 = 1
    result2 = 1

    for region in regions:
        robots = find_all_in_matrix(region, "@")
        result1 *= sum([find_shortest_path(region, robot, "S") for robot in robots])
        result2 *= find_shortest_path_2(region, tuple(robots), "S")

    print(result1)
    print(result2)
    return result1, result2


if __name__ == '__main__':
    assert solve('test_input') == (48384, 11424)
    solve('input')
