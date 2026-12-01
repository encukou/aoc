import sys
import collections
import math

data = sys.stdin.read().splitlines()

numbers = [int(n) for n in data]
print(numbers)

c = collections.Counter(numbers)


print('*** part 1:', math.prod(k for k, v in c.most_common(3)))




print('*** part 2:', math.prod(k for k, v in c.most_common()[-3:]))
