import fileinput
import re
from itertools import chain, product
from math import floor


def parse(line: str) -> list:
    commands = []
    for instructions in re.finditer(r'\[(.*?)\]', line.strip()):
        i = instructions.group(1)
        if len(i) == 1: commands.append(['app', i])
        elif i[0] == '*': commands.append(['mul', i[1:]])
        elif i[0] == '/': commands.append(['div', i[1:]])
        elif i[1] == '-': commands.append(['rep', (i[0], i[3])])
        elif i == 'oct': commands.append(['octal'])
        elif i == 'bksp': commands.append(['bksp'])
    return commands

def octal(state) -> str:
    return oct(int(state))[2:]

def bksp(state) -> str:
    return state if len(state) == 1 else state[:-1]

def rep(args, state: str) -> str:
    return state.replace(args[0], args[1])

def div(num, state) -> str:
    return str(floor(int(state) / int(num)))

def app(num, state) -> str:
    return num if state == '0' else state + num

def mul(num, state) -> str:
    return str(int(num) * int(state))

#def custom_product(list_e, repeat = 1):
#    for i in range(repeat):

def part2(commands: list) -> int:
    commands = [['app', '9'], ['mul', '9'], ['div', '2']]
    test = ['a', 'b', 'c']
    #print(f'commands: {commands}\n')
    print(f'test: {test}\n')

    print('With real product:')
    #for commands_chain in product(commands, repeat=2):
    #    print(commands_chain)
    for combination in product(test, repeat=2):
        print(combination)

    print('\nWith my product:')
    #for commands_chain in custom_product(commands, repeat=2):
    #    print(commands_chain)
    for combination in custom_product(test, repeat=3):
        print(combination)
    return 0

def part1(commands: list) -> int:
    nums = set()
    for commands_chain in chain.from_iterable(product(commands, repeat=i) for i in range(1, 4)):
        #print(f'{commands_chain =}')
        state: str = '0'
        for func_name, *args in commands_chain:
            ret = globals()[func_name](*args, state=state)
            if len(ret) < 5: state = ret
        nums.add(int(state))
    return sum(nums)

if __name__ == "__main__":
    with fileinput.input() as lines:
        data: str = "".join(lines)

    #print(f'Part1 solution is {part1(parse(data))}')
    print(f'\nPart2 solution is {part2(parse(data))}')
