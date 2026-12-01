from collections import Counter
from math import prod

with open('input.txt') as file:
    c = Counter(map(int, file.readlines()))

print('Part 1:', prod(x for x,_ in c.most_common(3)))
print('Part 2:', prod(x for x,_ in c.most_common()[-3:]))