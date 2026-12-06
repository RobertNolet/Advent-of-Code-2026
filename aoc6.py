from itertools import permutations

data = {}
for line in open('input.txt'):
    a, b = line.split('-')
    a = int(a)
    conns = {int(x) for x in b.split(',')}
    data[a] = data.get(a, set()) | conns
    for x in conns:
        data[x] = data.get(x, set()) | {a}

corners = {a for a,b in data.items() if len(b) == 2}
edges   = {a for a,b in data.items() if len(b) == 3}
centers = {a for a,b in data.items() if len(b) == 4}

grid = [[-1 for i in range(41)] for j in range(41)]

grid[0][0] = corners.pop()
for j in range(1,40):
    edge = (data[grid[0][j-1]] & edges).pop()
    edges.remove(edge)
    grid[0][j] = edge
corner = (data[grid[0][39]] & corners).pop()
corners.remove(corner)
grid[0][40] = corner
for i in range(1,40):
    edge = (data[grid[i-1][0]] & edges).pop()
    edges.remove(edge)
    grid[i][0] = edge
    for j in range(1,40):
        center = (data[grid[i-1][j]] & centers).pop()
        centers.remove(center)
        grid[i][j] = center
    edge = (data[grid[i-1][40]] & edges).pop()
    edges.remove(edge)
    grid[i][40] = edge
corner = (data[grid[39][0]] & corners).pop()
corners.remove(corner)
grid[40][0] = corner
for j in range(1,40):
    edge = (data[grid[40][j-1]] & edges).pop()
    edges.remove(edge)
    grid[40][j] = edge
corner = (data[grid[40][39]] & corners).pop()
corners.remove(corner)
grid[40][40] = corner

print('Part 1:', grid[20][20])

mycoords = {}
for i in range(41):
    for j in range(41):
        if grid[i][j] in {1,2,3,2026}:
            mycoords[grid[i][j]] = (i,j)

trafos = [
    lambda i,j: (+i,+j),
    lambda i,j: (-i,+j),
    lambda i,j: (+i,-j),
    lambda i,j: (-i,-j),
    lambda i,j: (+j,+i),
    lambda i,j: (-j,+i),
    lambda i,j: (+j,-i),
    lambda i,j: (-j,-i),
]

for trafo in trafos:
    i1,j1 = trafo(*mycoords[1])
    i2,j2 = trafo(*mycoords[2])
    i3,j3 = trafo(*mycoords[3])
    if (i1 - 47 == i2 - 29 == i3 - 56) and (j1 - 30 == j2 - 59 == j3 - 35):
        i, j = trafo(*mycoords[2026])
        print(f'Part 2: {i - i1 + 47},{j - j1 + 30}')
        break