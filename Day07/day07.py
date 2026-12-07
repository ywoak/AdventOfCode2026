import fileinput
from collections import defaultdict
from re import findall, search

type R = dict[str, tuple[list[str | None], str, str]]

def parse(data: str) -> R:
    relationship: R = defaultdict()

    for index, line in enumerate(data.splitlines()):
        if search('at', line) is not None:
            x, y = findall(r'\d+', line)
            name = search(r'(\w+)\sis', line)
            if name:
                name = name.group(1)
                relationship[name] = ([], x, y)

        elif search('between', line) is not None:
            name = search(r'(\w+)\sis', line)
            dep = search(r'between\s(\w+)\sand\s(\w+)', line)
            if name and dep:
                name = name.group(1)
                first_dep, second_dep = dep.groups()
                relationship[name] = ([first_dep, second_dep], f"int((dep_res['{first_dep}'][0] + dep_res['{second_dep}'][0]) / 2)", f"int((dep_res['{first_dep}'][1] + dep_res['{second_dep}'][1]) / 2)")

        else:
            name = search(r'(\w+)\sis', line)
            x, y = findall(r'[-+]\d+', line)
            dep = search(r'from\s(\w+)', line)
            if name and dep:
                name = name.group(1)
                dep = dep.group(1)
                relationship[name] = ([dep], f"dep_res['{dep}'][0] {x}", f"dep_res['{dep}'][1] {y}")

    return relationship

def get_pos(point: str, data: R) -> tuple[int, int]:
    dep, dx, dy = data[point]
    if not dep:
        return (int(dx), int(dy))

    dep_res = defaultdict(tuple[int, int])
    for d in dep:
        if d is not None:
            dep_res[d] = get_pos(d, data)
    return (eval(dx), eval(dy))

def part1(data: R) -> tuple[int, int]:
    return get_pos('SHOVEL', data)

if __name__ == "__main__":
    with fileinput.input() as lines:
        data: str = "".join(lines)

    print(f'Part1 solution is {part1(parse(data))}')
