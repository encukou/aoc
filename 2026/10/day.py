import sys
import math
from collections import deque, Counter
from functools import cached_property, cache
import heapq

data = sys.stdin.read().splitlines()
print(data)

DIRECTIONS = {'v': (+1, 0), '>': (0, +1), '<': (0, -1), '^': (-1, 0)}

class Area:
    def __init__(self):
        self.walls = set()
        self.robots = []
        self.shelters = []
        self.directions = {}
        self.distances = {}

    def print(self, robots=None):
        assert self.min_c == 0
        assert self.min_r == 0
        if robots is None:
            robots = self.robots
        for r in range(self.min_r, self.max_r+1):
            print(end=f'{r:3} ')
            for c in range(self.min_c, self.max_c+1):
                coords = r, c
                if coords in self.walls:
                    print('█▓', end='')
                elif 0:
                    print(f'{self.distances.get(coords)} '[:2], end='')
                elif coords in robots:
                    print('🤖', end='')
                elif coords in self.shelters:
                    print('🏠', end='')
                elif d := self.directions.get(coords):
                    print(f'{d} ', end='')
                else:
                    print('  ', end='')
            print()
        print(end='', flush=True)

    @cached_property
    def min_r(self): return min(r for r, c in self.walls)
    @cached_property
    def min_c(self): return min(c for r, c in self.walls)
    @cached_property
    def max_r(self): return max(r for r, c in self.walls)
    @cached_property
    def max_c(self): return max(c for r, c in self.walls)

    def add_paths(self):
        frontier = deque(self.shelters)
        self.distances.update((k, 0) for k in self.shelters)
        self.directions.update((k, '*') for k in self.shelters)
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
                self.distances[coords] = self.distances[r, c] + 1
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
        print(num)
        return num


area = Area()
areas = [area]
start_r = 0
for r, line in enumerate(data):
    if not line:
        area = Area()
        areas.append(area)
        start_r = r + 1
    else:
        r -= start_r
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

class State:
    def __init__(self, area, robots, prev, direction):
        self.area = area
        self.robots = tuple(robots)
        if prev is None:
            self.n_steps = 0
        else:
            self.n_steps = prev.n_steps + 1
        self.prev = prev
        self.direction = direction

    def __str__(self):
        r = ''.join(f'({r:2},{c:2})' for r, c in self.robots)
        st = self.n_steps
        sc = self.score
        return f'<{st:2}+{sc:2}={st+sc:2} [{r}] {self.steps!r}>'

    @cached_property
    def score(self):
        return max(area.distances[c] for c in self.robots)

    @cached_property
    def total(self):
        return self.n_steps + self.score

    @cached_property
    def is_goal(self):
        return self.score == 0

    @cached_property
    def steps(self):
        if self.prev is None:
            return ''
        return self.prev.steps + self.direction

    def __lt__(self, other):
        return self.total < other.total

Pair = cache(lambda r, c: (r, c))

def evaluate_part2(area):
    states = [State(area, area.robots, None, '*')]
    best = {}
    best_state = None
    best_state_steps = None
    i = 0
    while states:
        i += 1
        state = heapq.heappop(states)
        b = best.get(state.robots)
        if b is not None and state.n_steps >= b:
            continue
        if best_state_steps is not None and state.total >= best_state_steps:
            continue
        if i < 100 or i % 10000 == 0:
            if best_state is None:
                print('??', len(states), state)
            else:
                print(best_state_steps, len(states), len(best), state)
            print(sorted(Counter(s.total for s in states).items()), flush=True)
        best[state.robots] = state.n_steps
        if state.is_goal:
            print('new best:', state)
            area.print(state.robots)
            best_state = state
            best_state_steps = len(best_state.steps)
        for d, (dr, dc) in DIRECTIONS.items():
            new_robots = []
            for k in state.robots:
                r, c = k
                coords = Pair(r + dr, c + dc)
                if coords in area.walls:
                    new_robots.append((r, c))
                else:
                    new_robots.append(coords)
            new_state = State(area, new_robots, state, d)
            if (nb := best.get(new_state.robots)) is not None and new_state.n_steps >= nb:
                continue
            heapq.heappush(states, new_state)
    print('best:', best_state)
    return len(best_state.steps)

scores = []
for area in areas:
    area.print()
    scores.append(evaluate_part2(area))
print(scores)


print('*** part 2:', math.prod(scores))
# 4752991584 too high
