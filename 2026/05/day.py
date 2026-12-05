import sys
import re

data = sys.stdin.read().split()
print(data)

buttons = []
for s in data:
    assert s[0] == '['
    assert s[-1] == ']'
    s = s[1:-1]
    if s == 'oct':
        buttons.append(lambda value: int(f'{value:o}'))
    elif s == 'bksp':
        buttons.append(lambda value: value // 10)
    elif s[0] == '*':
        buttons.append(lambda value, _op=int(s[1:]): value * _op)
    elif s[0] == '/':
        buttons.append(lambda value, _op=int(s[1:]): value // _op)
    elif m := re.fullmatch(r'(\d+)->(\d+)', s):
        buttons.append(lambda value, _f=m[1], _t=m[2]: int(str(value).replace(_f, _t)))
    else:
        buttons.append(lambda value, _op=int(s): value * 10 + _op)

states = {0}
for n_presses in range(3):
    print(n_presses)
    new_states = set(states)
    for state in sorted(states):
        for button in buttons:
            new_state = button(state)
            print(f'{state!r} {button} -> {new_state!r}')
            new_states.add(new_state)
    print(sorted(new_states))
    states = new_states



print('*** part 1:', sum(states))

frontier = {0}
reachable = set()
while frontier:
    state = frontier.pop()
    if state in reachable:
        continue
    for button in buttons:
            new_state = button(state)
            print(f'{state!r} {button} -> {new_state!r}')
            if new_state < 1_0000:
                frontier.add(new_state)
    reachable.add(state)
    print(len(reachable))




print('*** part 2:', sum(reachable))
