
def parse(text):
    nums = {}
    for num in text.strip().split():
        if num in nums.keys():
            nums[num] += 1
        else:
            nums[num] = 1
    return nums


def part1(text):
    nums = parse(text)
    top3 = sorted([(v,int(k)) for k,v in nums.items()], reverse=True)[:3]
    return top3[0][1] * top3[1][1] * top3[2][1]


def part2(text):
    nums = parse(text)
    top3 = sorted([(v,int(k)) for k,v in nums.items()])[:3]
    return top3[0][1] * top3[1][1] * top3[2][1]
