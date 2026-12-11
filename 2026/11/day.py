import math
import sys
import re

data = sys.stdin.read().splitlines()
print(data)

INSTRUCTION_RE = re.compile(r'acc = (?P<plus>acc \+ )?(?P<x>-?\d+)(?P<minus> - acc)?(?: if acc (?P<cmp>[<>]) (?P<y>-?\d+))?')


def solve(start=2026, verbose=2, instruction_limit=None):
    acc = start
    mul = +1
    for lineno, line in enumerate(data):
        if instruction_limit is not None and lineno > instruction_limit:
            break
        if verbose >= 2:
            print(f'{acc} {'-+'[mul>0]} |{abs(acc-start)}| {line}', end=' ')
        m = INSTRUCTION_RE.fullmatch(line)
        if verbose >= 2:
            print(m.groups())
        if m['cmp'] == '>' and acc <= int(m['y']):
            continue
        if m['cmp'] == '<' and acc >= int(m['y']):
            continue
        if m['plus']:
            acc = acc + int(m['x'])
        if m['minus']:
            acc = int(m['x']) - acc
            mul = -mul
    if verbose >= 1:
        print(f'{acc} |{acc-start*mul}| {mul} !')
    return acc, mul

print('*** part 1:', solve()[0])

# result = A + start*F
# result + X = (X+A) + start * F
# X - result = X - (A + start*F) = (X-A) + start * -F

# result = A + start*F
# result - A = start*F
# (result - A)*F = start      # F in (-1, +1)
# start = result * F - A * F


class Numbers:
    def __init__(self):
        self.ranges = {(float('-inf'), float('inf'), 0, +1)}

    def __gt__(self, n): return '>', n
    def __lt__(self, n): return '<', n
    def __add__(self, n): return '+', n
    def __rsub__(self, n): return '-', n

    def __setitem__(self, subscript, value):
        def gen(gen=self.ranges):
            for r in gen:
                lo, hi, add, mul = r
                if subscript is all:
                    yield r, lo, hi, True
                else:
                    op, y = subscript
                    boundary = y * mul - add * mul
                    if self.lineno < 20:
                        print(f'  {r} {y=} {boundary=} {mul=} {op=} {value=}')
                    match mul, op:
                        case +1, '>':
                            boundary += 1
                            yield r, lo, boundary, False
                            yield r, boundary, hi, True
                        case +1, '<':
                            yield r, lo, boundary, True
                            yield r, boundary, hi, False
                        case -1, '>':
                            yield r, lo, boundary, True
                            yield r, boundary, hi, False
                        case -1, '<':
                            boundary += 1
                            yield r, lo, boundary, False
                            yield r, boundary, hi, True
                        case bad:
                            raise ValueError(bad)
        def gen(gen=gen()):
            op, x = value
            for (plo, phi, add, mul), lo, hi, do in gen:
                lo = max(plo, lo)
                hi = min(phi, hi)
                if lo >= hi:
                    continue
                if do:
                    match op:
                        case '+': yield lo, hi, x + add, mul
                        case '-': yield lo, hi, x - add, -mul
                        case bad: raise ValueError(bad)
                else:
                    yield lo, hi, add, mul
        def gen(gen=gen()):
            op, x = value
            prev_hi = float('-inf')
            for r in gen:
                lo, hi, add, mul = r
                if self.lineno < 20:
                    print(f'    {lo}..{hi}: {add} { {-1: '-', +1: '+'}[mul] } N')
                    self.verify_range(r, instruction_limit=self.lineno, full=(hi-lo)<10)
                yield r

                if lo != prev_hi:
                    raise ValueError('!')
                prev_hi = hi
        self.ranges = list(gen())

    def verify_range(self, r, instruction_limit=None, full=False):
        bad = 0
        lo, hi, add, mul = r
        margin = 26 if full else 2026
        if not math.isfinite(lo): lo = hi - margin if math.isfinite(hi) else -margin//2
        if not math.isfinite(hi): hi = lo + margin
        if not full:
            print(f'  {lo}..{hi}: ({add} { {-1: '-', +1: '+'}[mul] } N):')
        for start in range(lo, hi) if full else sorted({lo, (lo+hi) // 2, hi - 1}):
            expected = solve(start, verbose=0, instruction_limit=instruction_limit)
            got = add + mul * start, mul
            if expected != got or not full:
                print(f'    {start:5}: {expected[0]:5}/{expected[1]} {'≠='[expected == got]} {got[0]:5}/{got[1]}')
            if expected != got:
                solve(start, verbose=2, instruction_limit=instruction_limit)
                bad += 1
        return bad

    def verify(self, instruction_limit=None):
        print('check')
        bad = 0
        n_checks = 0
        for r in self.ranges:
            bad += self.verify_range(r, instruction_limit=instruction_limit)
        print(f'{bad=}')
        if bad:
            raise AssertionError()

    def count(self, result):
        n_hits = 0
        for lo, hi, add, mul in self.ranges:
            start = result * mul - add * mul
            if lo <= start < hi:
                print('->', start)
                n_hits += 1
        return n_hits


acc = Numbers()
for lineno, line in enumerate(data):
    print(line)
    m = INSTRUCTION_RE.fullmatch(line)
    if m['cmp'] == '>':
        act = acc > int(m['y'])
    elif m['cmp'] == '<':
        act = acc < int(m['y'])
    else:
        act = all
    acc.lineno = lineno
    if m['plus']:
        acc[act] = acc + int(m['x'])
    if m['minus']:
        acc[act] = int(m['x']) - acc
    if len(acc.ranges) < 100:
        try:
            acc.verify(instruction_limit=lineno)
        except:
            print(f'Trouble at line {lineno}: {line}')
            raise
        print(f'All good at line {lineno}: {line}', flush=True)
    else:
        print(f'({len(acc.ranges)}) Done line {lineno}: {line}', flush=True)
    print()

acc.verify()

print('*** part 2:', acc.count(2026))

#>     504:  <N.Y>N.Y>N.Y>Y>Y<N<Y<Y.Y  ≟  <N.Y>N.Y>N.Y>Y>Y<N<N<Y.Y
#>       2026 ! 2027:
