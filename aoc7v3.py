import numpy as np
import re

patloc  = re.compile(r'([A-Z]+)')
patat   = re.compile(r'([A-Z]+) is at ([\+\-]?\d+),([\+\-]?\d+)')
patfrom = re.compile(r'([A-Z]+) is ([\+\-]?\d+),([\+\-]?\d+) from ([A-Z]+)')
patbetw = re.compile(r'([A-Z]+) is between ([A-Z]+) and ([A-Z]+)')

with open('input.txt') as file:
    data = file.read()

index = {loc:i for i, loc in enumerate(set(patloc.findall(data)))}
data = data.split('\n')

A = np.zeros((len(data), len(index)+2), dtype = int)

for i, line in enumerate(data):
    if 'at' in line:
        loc, x, y = patat.match(line).groups()
        A[i,index[loc]] = 1
        A[i,-2] = int(x)
        A[i,-1] = int(y)
    elif 'from' in line:
        loc1, dx, dy, loc2 = patfrom.match(line).groups()
        A[i,index[loc1]] =  1
        A[i,index[loc2]] = -1
        A[i,-2] = int(dx)
        A[i,-1] = int(dy)
    elif 'between' in line:
        loc2, loc1, loc3 = patbetw.match(line).groups()
        A[i,index[loc1]] =  1
        A[i,index[loc2]] = -2
        A[i,index[loc3]] =  1

x = np.linalg.lstsq(A[:,:-2], A[:,-2])[0]
y = np.linalg.lstsq(A[:,:-2], A[:,-1])[0]

print(f"Part 1: {int(x[index['SHOVEL']])},{int(y[index['SHOVEL']])}")
print(f"Part 2: {int(x[index['X']])},{int(y[index['X']])}")
