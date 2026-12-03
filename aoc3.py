from itertools import combinations

with open('input.txt') as file:
    data = file.readlines()

trees = {(i,j) for i, line in enumerate(data) for j, c in enumerate(line) if c == '#'}

count1 = 0
count2 = 0
for (i1, j1), (i2, j2) in combinations(trees, 2):
    if (i1, j1) > (i2, j2):
         (i1, j1), (i2, j2) = (i2, j2), (i1, j1)
    (i3, j3) = (i2 + j2 - j1, j2 - (i2 - i1))
    (i4, j4) = (i1 + j2 - j1, j1 - (i2 - i1))
    count1 += {(i3, j3), (i4, j4)} < trees and i1 == i2
    count2 += {(i3, j3), (i4, j4)} < trees

print('Part 1:', count1)
print('Part 2:', count2//2)