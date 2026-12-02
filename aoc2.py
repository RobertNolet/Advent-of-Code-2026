
wp = {c:i for i,c in enumerate('roygbv')}
counts ={c:0 for c in 'roygbv'} 

with open('input.txt') as file:
    program = file.readline()

dist = 0
for c in program:
    counts[c] += 1
    dist += (wp[c] - 1 - dist) % 6 + 1

print('Part 1:', dist)

last = 4
while counts['vbgyo'[last]] == 0:
    last -= 1

dist = 6*len(program) - (last+1)

print('Part 2:', dist)