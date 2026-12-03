import sys
from collections import defaultdict

data = sys.stdin.read().splitlines()
print(data)

def solve(data):
    result = 0
    possibilities = defaultdict(list)
    for row, line in enumerate(data):
        for col, char in enumerate(line):
            if char == '#':
                for size, char in enumerate(line[col:]):
                    if size and char == '#':
                        col2 = col + size
                        possibilities[row + size].append((col, col2))
        print(row, len(possibilities))
        for col, col2 in possibilities.pop(row, ()):
            print()
            print(f"{line}: {row=}, {col=}, {col2=}")
            print(''.join(['^' if nj==col or nj==col2 else ' ' for nj, c in enumerate(line)]))
            if line[col] == '#' and line[col2] == '#':
                result += 1
                print('hit!', result)
    return result


print('*** part 1:', solve(data))

for expected, squares in (1, """
#...#
.....
.....
.....
#...#

.#..#
.....
.....
.#..#
.....

.....
.....
.##..
.##..
.....

#.###
.##.#
##.##
.#.#.
.##.#
"""), (2, """
#..#
.##.
.##.
#..#

#...#
.....
..#.#
.....
#.#.#

#...#..
.......
..#...#
.......
#...#..
.......
..#...#

.##..
.##.#
.....
#.##.
..##.
"""), (5, """
#.#.#
.....
#.#.#
.....
#.#.#
"""), (30, """
#####
#####
#####
#####
#####
"""):
    for square in squares.split('\n\n'):
        small_data = square.strip().splitlines()
        got = solve(small_data)
        print(small_data, ':', expected, '?=', got)
        assert expected == got


def solve2(data):
    result = 0
    for row, line in enumerate(data):
        print(line, row)
        for col, char in enumerate(line):
            if char == '#':
                for rsz, line2 in enumerate(data[row:]):
                    for csz, char in enumerate(line2[col+1:], start=1):
                        if rsz == csz == 0:
                            continue
                        if char == '#':
                            p = {(row, col), (row+rsz, col+csz), (row+csz, col-rsz), (row+rsz+csz, col+csz-rsz)}
                            print(p)
                            if any(r<0 or c<0 for r, c in p):
                                continue
                            if len(data) < 10:
                                for r, l in enumerate(data):
                                    for c, ch in enumerate(l):
                                        if (r, c) in p:
                                            print(end='\N{ESC}[34m')
                                        print(ch, end='\N{ESC}[m')
                                    print()
                            try:
                                corners = data[row+csz][col-rsz], data[row+rsz+csz][col+csz-rsz]
                            except IndexError:
                                continue
                            if corners == ('#', '#'):
                                result += 1
                                print('\N{ESC}[41mhit\N{ESC}[m', result)
    print('found:', result)
    return result


print('*** part 2:', solve2(data))


for expected, squares in (1, """
#...#
.....
.....
.....
#...#

.#...
....#
.....
#....
...#.

..#..
.....
#...#
.....
..#..

....#..
.......
#......
.......
......#
.......
..#....
"""), (6, """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#

..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""), (5, """
#.###
.##.#
##.##
.#.#.
.##.#
"""), (196, """
#######
#######
#######
#######
#######
#######
#######
"""):
    for square in squares.split('\n\n'):
        small_data = square.strip().splitlines()
        got = solve2(small_data)
        print(small_data, ':', expected, '?=', got)
        assert expected == got
