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



print('*** part 2:', ...)
