import sys
import re
from dataclasses import dataclass
from functools import cached_property

data = sys.stdin.read().splitlines()
print(data)

@dataclass
class At:
    instructions: dict
    x: int
    y: int

    @cached_property
    def coords(self):
        return self.x, self.y

@dataclass
class From:
    instructions: dict
    dx: int
    dy: int
    ref: str

    @cached_property
    def coords(self):
        rx, ry = instructions[self.ref].coords
        return rx + self.dx, ry + self.dy

@dataclass
class Between:
    instructions: dict
    ref_a: str
    ref_b: str

    @cached_property
    def coords(self):
        ax, ay = instructions[self.ref_a].coords
        bx, by = instructions[self.ref_b].coords
        return (ax + bx) / 2, (ay + by) / 2

instructions = {}
for line in data:
    if m := re.fullmatch(r'(\w+) is between (\w+) and (\w+)', line):
        instructions[m[1]] = Between(instructions, m[2], m[3])
    elif m := re.fullmatch(r'(\w+) is at (\d+),(\d+)', line):
        instructions[m[1]] = At(instructions, int(m[2]), int(m[3]))
    elif m := re.fullmatch(r'(\w+) is ([+-]\d+),([+-]\d+) from (\w+)', line):
        instructions[m[1]] = From(instructions, int(m[2]), int(m[3]), m[4])
    else:
        raise ValueError(line)


print('*** part 1:', '{:.0f},{:.0f}'.format(*instructions['SHOVEL'].coords))




print('*** part 2:', ...)
