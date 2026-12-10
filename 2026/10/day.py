import sys
from collections import deque

data = sys.stdin.read().splitlines()
print(data)

DIRECTIONS = {'v': (+1, 0), '>': (0, +1), '<': (0, -1), '^': (-1, 0)}

class Area:
    def __init__(self):
        self.walls = set()
        self.robots = []
        self.shelters = []
        self.directions = {}

    def print(self):
        min_r = min(r for r, c in self.walls)
        min_c = min(c for r, c in self.walls)
        max_r = max(r for r, c in self.walls)
        max_c = max(c for r, c in self.walls)
        for r in range(min_r-1, max_r+1):
            print(end=f'{r:3} ')
            for c in range(min_c, max_c+1):
                coords = r, c
                if coords in self.walls:
                    print('█▓', end='')
                elif coords in self.robots:
                    print('@ ', end='')
                elif coords in self.shelters:
                    print(' S', end='')
                elif d := self.directions.get(coords):
                    print(f'{d:2}', end='')
                else:
                    print('  ', end='')
            print()
        print(end='', flush=True)

    def add_paths(self):
        frontier = deque(self.shelters)
        while frontier:
            r, c = frontier.popleft()
            for d, (dr, dc) in DIRECTIONS.items():
                nr = r - dr
                nc = c - dc
                coords = nr, nc
                if coords in self.walls:
                    continue
                if coords in self.directions:
                    continue
                self.directions[coords] = d
                frontier.append(coords)

    def evaluate(self):
        num = 0
        for robot in self.robots:
            pos = robot
            while pos not in self.shelters:
                r, c = pos
                dr, dc = DIRECTIONS[self.directions[pos]]
                pos = r + dr, c + dc
                num += 1
        return num


area = Area()
areas = [area]
for r, line in enumerate(data):
    if not line:
        area = Area()
        areas.append(area)
    else:
        for c, char in enumerate(line):
            match char:
                case '#':
                    area.walls.add((r, c))
                case '@':
                    area.robots.append((r, c))
                case '.':
                    pass
                case 'S':
                    area.shelters.append((r, c))
                case _:
                    raise ValueError(char)

score = 1
for area in areas:
    area.add_paths()
    area.print()
    score *= area.evaluate()

print('*** part 1:', score)




print('*** part 2:', ...)
