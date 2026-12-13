from math import sqrt
from pprint import pprint

def add_connection(nodes, a, b):
    if a not in nodes.keys():
        nodes[a] = []
    if b not in nodes[a]:
        nodes[a].append(b)
    if b not in nodes.keys():
        nodes[b] = []
    if a not in nodes[b]:
        nodes[b].append(a)


def remove_connection(nodes, a, b):
    nodes[a].remove(b)
    nodes[b].remove(a)


def print_grid(grid):
    for r in range(len(grid)):
        print(' '.join([f'{node:4}' for node in grid[r]]))
        print()
    print()


def build_grid(nodes):
    width = int(sqrt(len(nodes)))
    grid = [['*' for _ in range(width)] for _ in range(width)]
    corners = [n for n,cs in nodes.items() if len(cs)==2]
    # set top edge
    grid[0][0] = corners[0]
    for c in range(width-1):
        grid[0][c+1] = [n for n in nodes[grid[0][c]] if  len(nodes[n])<4][0]
        remove_connection(nodes, grid[0][c], grid[0][c+1])
    # set remainder of grid
    for r in range(1,width):
        grid[r][0] = nodes[grid[r-1][0]][0]
        remove_connection(nodes, grid[r-1][0], grid[r][0])
        for c in range(width-1):
            prev = grid[r][c]
            over = grid[r-1][c+1]
            grid[r][c+1] = [n for n in nodes[grid[r][c]] if grid[r-1][c+1] in nodes[n]][0]
            remove_connection(nodes, grid[r][c], grid[r][c+1])
    return grid

def parse(text):
    nodes = {}
    for line in text.strip().split():
        a,bs = line.split('-')
        for b in bs.split(','):
            add_connection(nodes, a, b)
    return nodes


def flip(grid):
    width = len(grid)
    new_grid = [['*' for _ in range(width)] for _ in range(width)]
    for r in range(width):
        for c in range(width):
            new_grid[r][c] = grid[r][-1-c]
    return new_grid


def rotate(grid):
    width = len(grid)
    new_grid = [['*' for _ in range(width)] for _ in range(width)]
    for r in range(width):
        for c in range(width):
            new_grid[c][-r-1] = grid[r][c]
    return new_grid


def find(grid, nums):
    found = {n:None for n in nums}
    for r in range(len(grid)):
        for c in range(len(grid)):
            for num in found.keys():
                if grid[r][c]==num:
                    found[num] = (r,c)
                    if all(found.values()):
                        return found


def test(grid, targets):
    found = find(grid, ['1','2','3'])
    n1,n2,n3 = found['1'], found['2'], found['3']
    # r,c = offsets
    r,c = targets[0][0]-n1[0], targets[0][1]-n1[1]
    if (n2[0]+r, n2[1]+c) == targets[1]:
        if (n3[0]+r, n3[1]+c) == targets[2]:
            r2026,c2026 = find(grid, ['2026',])['2026']
            return r2026+r, c2026+c
    return False


def part1(text):
    nodes = parse(text)
    grid = build_grid(nodes)
    mid = len(grid)//2
    return grid[mid][mid]


def part2(text):
    nodes = parse(text)
    grid = build_grid(nodes)
    targets = [(47,30), (29,59), (56,35)]
    while True:
        result = test(grid, targets)
        if result is not False:
            return result
        flipped = flip(grid)
        result = test(flipped, targets)
        if result is not False:
            return result
        grid = rotate(grid)
        
