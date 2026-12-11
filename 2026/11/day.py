import sys
import re

data = sys.stdin.read().splitlines()
print(data)

INSTRUCTION_RE = re.compile(r'acc = (?P<plus>acc \+ )?(?P<x>-?\d+)(?P<minus> - acc)?(?: if acc (?P<cmp>[<>]) (?P<y>-?\d+))?')


acc = 2026
for line in data:
    print(acc, line, end=' ')
    m = INSTRUCTION_RE.fullmatch(line)
    print(m.groups())
    if m['cmp'] == '>' and acc <= int(m['y']):
        continue
    if m['cmp'] == '<' and acc >= int(m['y']):
        continue
    if m['plus']:
        acc = acc + int(m['x'])
    if m['minus']:
        acc = int(m['x']) - acc

print('*** part 1:', acc)




print('*** part 2:', ...)
