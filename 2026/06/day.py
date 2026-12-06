import sys
from collections import defaultdict

data = sys.stdin.read().splitlines()
data.sort(key=len, reverse=True)
print(data)

connections = defaultdict(set)
for line in data:
    f, tt = line.split('-')
    for t in tt.split(','):
        connections[int(f)].add(int(t))
        connections[int(t)].add(int(f))

print(connections)
corners = None
remaining = connections
while remaining:
    minc = min(len(tt) for f, tt in remaining.items())
    removed = {f for f, tt in remaining.items() if len(tt) == minc}
    print(sorted(removed))
    remaining = {
        f: tt - removed
        for f, tt in remaining.items()
        if f not in removed
    }
    if not corners:
        corners = removed

[result] = removed

print('*** part 1:', result)


if len(data) < 100:
    goal_coords = {1: (11+20j), 2: (10+22j), 3: (12+20j)}
    goal_id = 7
else:
    goal_coords = {1: (47+30j), 2: (29+59j), 3: (56+35j)}
    goal_id =2026

min_corner = min(corners)
row = [min_corner, min(connections[min_corner])]
[next0] = connections[min_corner] - {row[1]}
next_row = [next0]
while True:
    print(row)
    print(next_row)
    print(row[-1], next_row[-1], connections[row[-1]], connections[next_row[-1]])
    [nextn] = connections[row[-1]] & connections[next_row[-1]] - {row[-2]}
    next_row.append(nextn)
    print(row[-2], nextn, connections[row[-1]])
    if len(connections[row[-1]]) == 2:
        break
    [rown] = connections[row[-1]] - {row[-2], nextn}
    row.append(rown)
print(row)
print(next_row)
rows = [row, next_row]
while len(connections[rows[-1][0]]) > 2:
    prevprev_row = rows[-2]
    prev_row = rows[-1]
    ignored = set(prev_row + prevprev_row)
    new_row = []
    for i, prevn in enumerate(prev_row):
        [nextn] = connections[prevn] - ignored
        new_row.append(nextn)
    print(new_row)
    rows.append(new_row)
coords = {i: complex(r, c) for r, row in enumerate(rows) for c, i in enumerate(row)}
print(f'{coords[1]=}')
print(f'{coords[2]=}')
print(f'{coords[3]=}')
for a in -1, +1, -1j, +1j:
    for b in -1, +1, -1j, +1j:
        print(a, b)
        tr = 0
        def g(c):
            return c.real * a + c.imag * b + tr
        tr = goal_coords[1] - g(coords[1])
        print(f'{tr=}')

        for i in 1, 2, 3:
            print(f'[{i}]: {g(coords[i])=} {goal_coords[i]=}')
            if g(coords[i]) != goal_coords[i]:
                break
        else:
            break
    else:
        continue
    break

goal_pos = g(coords[goal_id])
print(goal_pos)

print(f'*** part 2: {goal_pos.real:.0f},{goal_pos.imag:.0f}')
