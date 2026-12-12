from itertools import product


def valid(pattern, barcode):
    length = len(barcode)
    while len(pattern) < length:
        pattern += pattern
    pattern = pattern[:length]
    for i in range(length):
        if barcode[i] != '?' and barcode[i] != pattern[i]:
            return False
    return True


def part1(text):
    barcodes = text.strip().split()
    total = 0
    for barcode in barcodes:
        colors = set(barcode)
        found = False
        for i in range(max(1,len(colors)-1),len(barcode)+1):
            for combo in product(colors, repeat=i):
                if valid(combo, barcode):
                    total += i
                    found = True
                    break    
            if found:
                break
    return total


def part2(text):
    barcode = ''.join(text.strip().split())
    colors = set(barcode)
    colors.remove('?')
    for length in range(len(colors),len(barcode)+1):
        pattern = list(barcode[:length])
        offset = 1
        match = True
        while length*offset < len(barcode):
            snippet = barcode[length*offset:length*(offset+1)]
            for c in range(len(snippet)):
                if pattern[c]=='?':
                    if snippet[c] !='?':
                        pattern[c] = snippet[c]
                else:
                    if snippet[c]!='?' and pattern[c]!=snippet[c]:
                        match = False
                        break
            if match:
                offset += 1
            else:
                break
        if match:
            return length

