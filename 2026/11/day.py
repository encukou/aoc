import collections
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

class Numbers:
    def __init__(self):
        self.ranges = collections.Counter([Range()])

    def __gt__(self, n): return '>', n
    def __lt__(self, n): return '<', n
    def __add__(self, n): return '+', n
    def __rsub__(self, n): return '-', n

    def apply(self, cmp, y, op, x):
        src = self.ranges
        self.ranges = collections.Counter()
        for r, count in (src.items()):
            print(f'{count} × {r}')
            if cmp == '>':
                a, b = r.split(y + 1)
                self.add(a, count)
                self.add(b, count, (op, x))
            elif cmp == '<':
                a, b = r.split(y)
                self.add(a, count, (op, x))
                self.add(b, count)
            else:
                self.add(r, count, (op, x))

    def add(self, r, count, oper=None):
        if r.lo <= r.hi:
            if oper:
                new = r.apply(*oper)
                print(f'  → {count} × {r} → {new}')
            else:
                new = r
                print(f'  → {count} × {r} = {new}')
            self.ranges.update({new: count})
        else:
            print(f'  × 0 × {r}')

    def count(self, n):
        return sum(c if n in r else 0 for r, c in self.ranges.items())

class Range:
    __slots__ = ['lo', 'hi']
    def __init__(self, lo=float('-inf'), hi=float('inf')):
        self.lo = lo
        self.hi = hi

    def __str__(self):
        return f'{self.lo}..{self.hi}'

    def split(self, mid):
        yield Range(self.lo, min(mid-1, self.hi))
        yield Range(max(mid, self.lo), self.hi)

    def apply(self, op, x):
        if op == '+':
            return Range(self.lo + x, self.hi + x)
        if op == '-':
            return Range(x - self.hi, x - self.lo)
        raise ValueError(op)

    def __hash__(self):
        return hash(self.lo) ^ hash(self.hi)

    def __eq__(self, other):
        return self.lo == other.lo and self.hi == other.hi

    def __lt__(self, other):
        return (self.lo, self.lo) < (other.hi, other.hi)

    def __contains__(self, num):
        return self.lo <= num <= self.hi

acc = Numbers()
for lineno, line in enumerate(data):
    print(line)
    m = INSTRUCTION_RE.fullmatch(line)
    acc.apply(m['cmp'], int(m['y'] or 0), '+' if m['plus'] else '-', int(m['x']))
    print(f'({len(acc.ranges)}) Done line {lineno}: {line}', flush=True)
    print()

print('*** part 2:', acc.count(2026))

#>     504:  <N.Y>N.Y>N.Y>Y>Y<N<Y<Y.Y  ≟  <N.Y>N.Y>N.Y>Y>Y<N<N<Y.Y
#>       2026 ! 2027:
