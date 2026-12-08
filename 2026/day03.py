

def part1(text):
    grid = text.strip().split('\n')
    height, width = len(grid), len(grid[0])
    count = 0
    for r in range(height-1):
        for c in range(width-1):
            if grid[r][c] == '#':
                for c2 in range(c+1,width):
                    if grid[r][c2] == '#':
                        r2 = r + (c2-c)
                        if r2 < len(grid):
                            if grid[r2][c] == '#':
                                if grid[r2][c2] == '#':
                                    count += 1
    return count


def part2(text):
    grid = text.strip().split('\n')
    height, width = len(grid), len(grid[0])
    count = part1(text)
    for r1 in range(height-1):
        for c1 in range(width-1):
            if grid[r1][c1] == '#':
                for r2 in range(r1+1,height):
                    for c2 in range(c1+1,width):
                        if grid[r2][c2] == '#':
                            r3 = r1 + (c2 - c1)
                            r4 = r3 + (r2 - r1)
                            c3 = c1 - (r2 - r1)
                            c4 = c2 - (c1 - c3)
                            if r4>=height or c3<0:
                                continue
                            if grid[r3][c3] == '#':
                                if grid[r4][c4] == '#':
                                    count += 1
    return count

