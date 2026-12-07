

def part1(text):
    program = text.strip()
    path = 'roygbv'
    pointer = 0
    distance = 0
    for char in program:
        while True:
            distance += 1
            pointer = (pointer + 1) % len(path)
            if path[pointer] == char:
                break
    return distance


def part2(text):
    path = 'roygbv'
    colors = {c:text.count(c) for c in path}
    size = len(text.strip())
    distance, pointer = 0, 0
    while size > 0:
        for x in range(len(path),0,-1):
            c = path[(pointer+x)%len(path)]
            if colors[c] > 0:
                colors[c] -= 1
                distance += x
                pointer = (pointer+x) % len(path)
                break
        size -= 1
    return distance
