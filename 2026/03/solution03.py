from utils import read_matrix


def solve(filename: str):
    matrix, n, m = read_matrix(filename)

    result1 = 0
    for r in range(n):
        for c in range(m):
            i_max = min(n - r, m - c)
            for i in range(1, i_max):
                if matrix[r][c] == '#' and matrix[r + i][c] == '#' and matrix[r][c + i] == '#' and matrix[r + i][
                    c + i] == '#':
                    result1 += 1
    print(result1)

    result2 = 0
    for r in range(n):
        for c in range(m):
            i_max = min(n - r, m - c)
            for i in range(1, i_max):  # rechts
                for k in range(0, min(n - r, c + 1)):  # unten
                    if r + i < n and c - k >= 0 and r + k < n and c + i < m and r + k + i < n and c + i - k >= 0 and \
                            matrix[r][c] == '#' and matrix[r + i][c - k] == '#' and matrix[r + k][c + i] == '#' and \
                            matrix[r + k + i][c + i - k] == '#':
                        result2 += 1
    print(result2)

    return result1, result2


if __name__ == '__main__':
    assert solve('test_input') == (1, 5)
    assert solve('test_input2') == (91, 196)
    assert solve('input') == (377, 1773)
