
with open('input.txt') as file:
    barcodes = file.read().split()

def solve(barcode):
    for i in range(1, len(barcode)):
        if all(len(set(barcode[j::i]) - {'?'}) < 2 for j in range(i)):
            return i
    return len(barcode)

print('Part 1:', sum(map(solve, barcodes)))
print('Part 2:', solve(''.join(barcodes)))