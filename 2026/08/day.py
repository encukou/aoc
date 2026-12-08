import sys
import re

data = sys.stdin.read().splitlines()

for line in data:
    print(line)
    if m := re.match('Seed: (.+)', line):
        SEED = m[1]
    if m := re.match('Password start: (.+)', line):
        START = int(m[1]) - 1
    if m := re.match('Password length: (.+)', line):
        LENGTH = int(m[1])

END = START + LENGTH

state = SEED
step_no = 0
while len(state) < END:
    print(f'{step_no=} {state=}')
    state += ''.join(reversed(state[step_no:step_no+step_no+1]))
    step_no += 1


print('*** part 1:', state[START:END])




print('*** part 2:', ...)
