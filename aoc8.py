from math import sqrt
from functools import cache

# Puzzle input
seed = "tqwjdmvk"
start = 1622
length = 16

@cache
def password(x):
    if x < len(seed):
        return seed[x]

    n = int((sqrt(1 + 8*(x - len(seed)))-1)/2)
    xnew = 2*n + n*(n+1)//2 + len(seed) - x
    return password(xnew)

print('Part 1:',''.join(password(start-1+i) for i in range(length)))
print('Part 2:',''.join(password(100000000000000 + start-1+i) for i in range(length)))