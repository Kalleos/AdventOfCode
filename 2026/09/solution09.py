from utils import read_matrix, print_matrix, find_all_in_matrix


def parse_input(filename: str) -> list[str]:
    lines = []
    with open(filename) as file:
        lines = file.read().splitlines()
    return lines


def has_wall_above(board, i, j):
    return i == 0 or board[i-1][j] in ['#', 'L', 'J', '-']


def has_wall_below(board, n, m, i, j):
    return i == n - 1 or board[i+1][j] in ['#', 'F', '7', '-']


def has_wall_right(board, n, m, i, j):
    return j == m - 1 or board[i][j+1] in ['#', 'F', 'L', '|']


def has_wall_left(board, i, j):
    return j == 0 or board[i][j-1] in ['#', '7', 'J', '|']


def has_connection_left(board, i, j):
    return j > 0 and board[i][j-1] in ['L', 'F', '-']

def has_connection_above(board, i, j):
    return i > 0 and board[i-1][j] in ['7', 'F', '|']

def has_connection_below(board, n, m, i, j):
    return i < n - 1 and board[i+1][j] in ['L', 'J', '|']

def has_connection_right(board, n, m, i, j):
    return j < m - 1 and board[i][j+1] in ['7', 'J', '-']


def get_position_factor(i, j):
    return 1 + i + 1000 * j


def get_print_time(board, n, m):
    times = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '#': 0, '.': 0}
    summe = 0
    for i in range(n):
        for j in range(m):
            summe += times[board[i][j]] * get_position_factor(i, j)
    return summe


def solve(filename: str):
    board, n, m = read_matrix(filename)

    has_changed = True
    while has_changed:
        has_changed = False
        for i in range(n):
            for j in range(m):
                if board[i][j] != '.':
                    continue
                if has_wall_above(board, i, j) and has_wall_left(board, i, j) or has_connection_below(board, n, m, i, j) and has_connection_right(board, n, m, i, j):
                    has_changed = True
                    board[i][j] = 'F'
                if has_wall_above(board, i, j) and has_wall_right(board, n, m, i, j) or has_connection_left(board, i, j) and has_connection_below(board, n, m, i, j):
                    has_changed = True
                    board[i][j] = '7'
                if has_wall_below(board, n, m, i, j) and has_wall_left(board, i, j) or has_connection_above(board, i, j) and has_connection_right(board, n, m, i, j):
                    has_changed = True
                    board[i][j] = 'L'
                if has_wall_below(board, n, m, i, j) and has_wall_right(board, n, m, i, j) or has_connection_above(board, i, j) and has_connection_left(board, i, j):
                    has_changed = True
                    board[i][j] = 'J'
                if has_connection_left(board, i, j) and has_connection_right(board, n, m, i, j) or has_wall_above(board, i, j) and has_wall_below(board, n, m, i, j):
                    has_changed = True
                    board[i][j] = '-'
                if has_connection_above(board, i, j) and has_connection_below(board, n, m, i, j) or has_wall_left(board, i, j) and has_wall_right(board, n, m, i, j):
                    has_changed = True
                    board[i][j] = '|'

    #print_matrix(board)

    result = get_print_time(board, n, m)

    print(result)
    return result


if __name__ == '__main__':
    assert solve('test_input') == 290521
    assert solve('test_input2') == 50104
    assert solve('test_input3') == 1853455
    solve('input')
