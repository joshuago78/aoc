from itertools import product


class Button(object):

    def __init__(self, num=None):
        self.num = None if num is None else int(num)

    def __repr__(self):
        return f'<{str(type(self)).split('.')[-1][:-2]} num={self.num}>'


class Append(Button):

    def press(self, value):
        if value == '0':
            return str(self.num)
        return f'{value}{self.num}'


class Multiply(Button):

    def press(self, value):
        return str(int(value) * self.num)


class Divide(Button):

    def press(self, value):
        return str(int(value) // self.num)


class Replace(Button):

    def __init__(self, old, new):
        self.old = old
        self.new = new

    def __repr__(self):
        return f'<Replace old={self.old} new={self.new}'

    def press(self, value):
        while self.old in value:
            index = value.index(self.old)
            value = value[:index] + self.new + value[index+len(self.old):]
        return value


class Octal(Button):

    def press(self, value):
        return oct(int(value))[2:]


class Backspace(Button):

    def press(self, value):
        if len(value) == 1:
            return '0'
        return value[:-1]


def parse(text):
    segments = text.split()
    buttons = []
    for segment in segments:
        chars = segment[1:-1]
        if chars == 'bksp':
            buttons.append(Backspace())
        elif chars == 'oct':
            buttons.append(Octal())
        elif '->' in chars:
            old, new = chars.split('->')
            buttons.append(Replace(old, new))
        elif chars.startswith('/'):
            buttons.append(Divide(chars[1:]))
        elif chars.startswith('*'):
            buttons.append(Multiply(chars[1:]))
        else:
            buttons.append(Append(chars))
    return buttons


def part1(text):
    buttons = parse(text)
    numbers = []
    for combo in product(buttons, repeat=3):
        value = '0'
        for button in combo:
            value = button.press(value)
        numbers.append(int(value))
    return sum(set(numbers))


def part2(text):
    buttons = parse(text)
    numbers = set([0])
    new_nums = [0,]
    while len(new_nums) > 0:
        new_nums = []
        for button in buttons:
            for value in numbers:
                new_val = button.press(str(value))
                if len(new_val) < 5 and int(new_val) not in numbers:
                    new_nums.append(int(new_val))
        numbers = numbers.union(new_nums)
    return sum(numbers)









