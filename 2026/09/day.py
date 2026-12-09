import sys
from functools import partial, Placeholder

data = sys.stdin.read().splitlines()
print(data)

def print_board(board):
    min_r = min(r for r, c in board)
    min_c = min(c for r, c in board)
    max_r = max(r for r, c in board)
    max_c = max(c for r, c in board)
    G = {'F': '╭', '7': '╮', 'J': '╯', 'L': '╰', '-': '─', '|': '│'}
    for r in range(min_r, max_r+1):
        print(end=f'{r:3} ')
        for c in range(min_c, max_c+1):
            ch = board[r, c]
            print(G.get(ch, ch), end='')
        print()

def bottom(tile):
    match tile:
        case '#': return '#'
        case '.': return '.'
        case '7': return '+'
        case 'F': return '+'
        case 'L': return '#'
        case 'J': return '#'
        case '-': return '#'
        case '|': return '+'
        case _:
            raise ValueError(tile)

def left(tile):
    match tile:
        case '#': return '#'
        case '.': return '.'
        case 'F': return '#'
        case '7': return '+'
        case 'J': return '+'
        case 'L': return '#'
        case '|': return '#'
        case '-': return '+'
        case _:
            raise ValueError(tile)

def top(tile):
    match tile:
        case '#': return '#'
        case '.': return '.'
        case 'F': return '#'
        case '7': return '#'
        case 'J': return '+'
        case 'L': return '+'
        case '-': return '#'
        case '|': return '+'
        case _:
            raise ValueError(tile)

def right(tile):
    match tile:
        case '#': return '#'
        case '.': return '.'
        case 'F': return '+'
        case 'L': return '+'
        case '7': return '#'
        case 'J': return '#'
        case '-': return '+'
        case '|': return '#'
        case _:
            raise ValueError(tile)

def solve(lines):
    board = {}
    for r, line in enumerate(lines):
        for c, char in enumerate(line):
            board[r, c] = char
    def get(r, c):
        return board.get((r, c), '#')
    def set(r, c, f):
        nonlocal go_on
        board[r, c] = f
        go_on = True
    go_on = True
    while go_on:
        go_on = False
        print('B:')
        print_board(board)
        for (r, c), element in board.items():
            if element == '.':
                edges = bottom(get(r-1, c)) + left(get(r, c+1)) + top(get(r+1, c)) + right(get(r, c-1))
                if edges.count('.') > 2:
                    continue
                if edges.count('.') == 2 and '+' in edges and '#' in edges:
                    continue
                if edges.count('+') == 2:
                    edges = edges.replace('.', '#')
                if edges.count('#') == 2:
                    edges = edges.replace('.', '+')
                match edges:
                    case '#++#': set(r, c, 'F')
                    case '##++': set(r, c, '7')
                    case '++##': set(r, c, 'L')
                    case '+##+': set(r, c, 'J')
                    case '#+#+': set(r, c, '-')
                    case '+#+#': set(r, c, '|')
                    case _:
                        raise ValueError(edges)
                print(r, c, get(r, c))
    TIMES = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '.': 0, '#': 0}
    time = 0
    for (r, c), element in board.items():
        elem_time = (1 + r + (c * 1000)) * TIMES[element]
        time += elem_time
        if r < 50 and c < 50:
            print(r, c, element, elem_time, '->', time)
    return time


print('*** part 1:', solve(data))

assert solve("""
F-7
|#|
L-J
""".strip().splitlines()) == 50104

assert solve("""
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
""".strip().splitlines()) == 1853455




print('*** part 2:', ...)
