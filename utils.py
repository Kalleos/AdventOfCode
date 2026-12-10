def print_matrix(matrix):
    if len(matrix) > 0:
        max_length = max([max([len(str(c)) for c in row]) for row in matrix])
        print('#' * ((max_length + 1) * len(matrix[0])))
        for row in matrix:
            print(' '.join([str(c).rjust(max_length, ' ') for c in row]))
        print('#' * ((max_length + 1) * len(matrix[0])))
    else:
        print('[]')


def get_dimensions(matrix):
    return len(matrix), len(matrix[0])


def find_all_in_matrix(matrix, c):
    return [(i, j) for i in range(len(matrix)) for j in range(len(matrix[0])) if matrix[i][j] == c]


def read_matrix(filename: str) -> tuple[list[list[str]], int, int]:
    matrix = []
    with open(filename) as file:
        for line in file.read().splitlines():
            matrix.append(list(line))
    n = len(matrix)
    m = 0 if n == 0 else len(matrix[0])
    return matrix, n, m


def read_matrices(filename: str) -> list[list[list[str]]]:
    with open(filename) as file:
        matrix_strs = file.read().split("\n\n")
        return [[list(line) for line in matrix_str.split("\n")] for matrix_str in matrix_strs]
