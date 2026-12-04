import sys

data = sys.stdin.read().splitlines()
print(data)

def solve(string):
    for length in range(1, len(string)+1):
        print(length)
        instructions = '?' * length
        for i in range(0, len(string), length):
            sub = (string + '?' * length)[i:i+length]
            new_instructions = []
            try:
                for ci, cs in zip(instructions, sub):
                    if ci == cs:
                        new_instructions.append(ci)
                    elif ci == '?':
                        new_instructions.append(cs)
                    elif cs == '?':
                        new_instructions.append(ci)
                    else:
                        print(print(instructions, sub, '!!', new_instructions))
                        raise ValueError
                print(instructions, sub, '=>', new_instructions)
                instructions = ''.join(new_instructions)
            except ValueError:
                break
        else:
            return len(instructions)


print('*** part 1:', sum(solve(string) for string in data))


assert solve("""rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r""".replace('\n', '')) == 16


print('*** part 2:', solve(''.join(data)))
