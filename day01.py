import fileinput
from collections import Counter
from math import prod


def parse(data) -> tuple[list[int], Counter[int]] :
    ids = [int(id) for id in data.splitlines()]
    counter = Counter(ids)
    return ids, counter

def part2(ids: list[int], counter: Counter[int]) -> int:
    return prod([e[0] for e in counter.most_common()[-3:]])

def part1(ids: list[int], counter: Counter[int]) -> int:
    return prod([e[0] for e in counter.most_common(3)])

if __name__ == "__main__":
    with fileinput.input() as lines:
        data: str = "".join(lines)

    ids, counter = parse(data)
    print(f'Part1 solution is {part1(ids, counter)}')
    print(f'Part2 solution is {part2(ids, counter)}')
