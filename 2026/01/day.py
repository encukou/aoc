import sys
import collections
import math

data = [int(n) for n in sys.stdin.read().splitlines()]
print(data)

counter = collections.Counter(data)

print('*** part 1:', math.prod(num for num, count in counter.most_common(3)))

print('*** part 2:', math.prod(num for num, count in counter.most_common()[-3:]))
