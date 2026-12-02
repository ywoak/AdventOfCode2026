import fileinput
from itertools import pairwise, product

ORDER: tuple[str, ...] = ('r', 'o', 'y', 'g', 'b', 'v')

def part2(data: str, current: str) -> int:
    acc = 0
    while data :
        choices = product(current, data)
        distance, choice = max((calc(combo) for combo in choices), key= lambda x: x[0])

        #update variables for next loop
        _, next = choice
        acc += distance
        current = next
        data = data[0:data.index(current)] + data[data.index(current) + 1:]
    return acc

def calc(combo: tuple[str, str]) -> tuple[int, tuple[str, str]]:
    prev, next = combo
    prevI: int = ORDER.index(prev)
    for dist, elem in enumerate(range(prevI, prevI + 6)):
        if ORDER[elem % 6] == next: break 
    return (6, combo) if not dist else (dist, combo)

def part1(data: str) -> int:
    return sum(calc(distance)[0] for distance in pairwise('r' + data))

if __name__ == "__main__":
    with fileinput.input() as lines:
        data: str = "".join(lines).strip()

    print(f'Part1 solution is {part1(data)}')
    print(f'Part2 solution is {part2(data, 'r')}')
