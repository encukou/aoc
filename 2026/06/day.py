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
while connections:
    minc = min(len(tt) for f, tt in connections.items())
    removed_connections = {f for f, tt in connections.items() if len(tt) == minc}
    print(sorted(removed_connections))
    connections = {
        f: tt - removed_connections
        for f, tt in connections.items()
        if f not in removed_connections
    }

[result] = removed_connections

print('*** part 1:', result)




print('*** part 2:', ...)
