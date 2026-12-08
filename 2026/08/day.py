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
    state += ''.join(reversed(state[step_no:step_no+step_no+1]))
    step_no += 1
    print(f'{step_no=:2} {state=}')

def find_source(x):
    lo = 0
    hi = x
    while True:
        mid = (lo + hi) // 2
        result = mid * (1 + mid) // 2
        nextresult = (mid+1) * (1 + (mid+1)) // 2
        #print(f'> {lo=} {mid=} {hi=} {x=} {result=} {nextresult=}')
        if result <= x < nextresult:
            r_len = nextresult - result
            r_pos = x - result
            return mid + r_len - r_pos - 1
        elif result < x:
            lo = mid + 1
        else:
            hi = mid
    print(x, lo, x * (1 + x) // 2, '!')
    return lo


def letter(i):
    if i < len(SEED):
        return SEED[i]
    src = find_source(i - len(SEED))
    return letter(src)


print(' ' * 18, end='')
for i in range(END):
    li = letter(i)
    print(li, end='')
    assert li == state[i]
print()

print('                       01234567890', flush=True)
for i in range(20):
    src = find_source(i)
    print(' ' * (i + 22), f'{src}', flush=True)

print('*** part 1:', ''.join(letter(i) for i in range(START, END)))

START += 100000000000000
END = START + LENGTH


print('*** part 2:', ''.join(letter(i) for i in range(START, END)))

# .. .  .   .     .      .       .        .        .          .
# 012345
#       0
#        21
#          543
#

# start = n * (1 + n) // 2
# 2 * start = n + n**2
