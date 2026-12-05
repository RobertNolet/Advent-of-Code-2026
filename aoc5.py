from itertools import product

data = "[*5] [6] [0->9] [/3] [1->9] [bksp] [oct] [*6] [7]".split()

def run(x, op):
    if len(op) == 3:
        return 10*x + int(op[1])
    if op[1] == '*':
        return x*int(op[2])
    if op[1] == '/':
        return x//int(op[2])
    if op[2:4] == '->':
        return int(str(x).replace(op[1], op[4]))
    if op == '[oct]':
        return int(oct(x)[2:])
    if op == '[bksp]':
        return x//10

print('Part 1:', sum(set(run(run(run(0, op1), op2), op3) for op1, op2, op3 in product(data, repeat=3))))

visited = set()
tocheck = {0}

while tocheck:
    x = tocheck.pop()
    visited.add(x)
    for op in data:
        y = run(x, op)
        if y not in visited and y < 10000:
            tocheck.add(y)
    
print('Part 2:', sum(visited))
     