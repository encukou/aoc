import sys

data = sys.stdin.read().strip()
print(data)

PATH = 'roygbv'

def travel(string):
    print()
    print(string)
    total = 0
    position = 0
    for c in string:
        print(PATH * (total//len(PATH)+3))
        print(' ' * (total+position) + '^')
        print(f'{c}:')
        try:
            next_pos = PATH.index(c, position+1)
        except ValueError:
            total += len(PATH)
            next_pos = PATH.index(c)
        position = next_pos

    print(PATH * (total//len(PATH)+3))
    print(' ' * (total+position) + '^')

    return total + position


print('*** part 1:', travel(data))

for test, expected in ('roygbv', 11), ('vbgyor', 30), ('vvvvvv', 35):
    assert travel(test) == expected, (test, travel(test))


def rearranged_travel(string):
    rearranged = sorted(string, key=((PATH[0] + PATH[-1:0:-1]).index))
    return travel(rearranged)



print('*** part 2:', rearranged_travel(data))


for test, expected in ('rybryb', 32), ('vrvbvg', 33), ('groovyyoyo', 55), ('roygbvroygbvroygbv', 103):
    assert rearranged_travel(test) == expected