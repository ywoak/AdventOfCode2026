import fileinput
from collections import deque
from itertools import pairwise
from math import prod

type Section = tuple[int, int]
type Sections = list[Section]
type Pos = tuple[int, int]

def is_crystal_downwards(region, row: int, col: int) -> bool:
    upper_bound = len(region) - 1
    while row < upper_bound:
        if region[row][col] != '#':
            return False
        row += 1
    return True

def get_sections(s_region) -> Sections:
    isolation_layer = []
    upper_row = 0
    for col, pos in enumerate(s_region[upper_row]):
        if is_crystal_downwards(s_region, upper_row, col):
            isolation_layer.append(col)
    return [p for p in pairwise(isolation_layer)]

def parse(line: str) -> list[tuple[list[str], Sections]]:
    return [
        (s_region := region.splitlines(), get_sections(s_region))
        for region in line.strip().split('\n\n')
    ]

def get_pos_for_section(region, start, end, to_find):
    for row, line in enumerate(region):
        for col, pos in enumerate(line):
            if pos == to_find and start < col < end:
                return row, col
    return -1, -1

def bfs(region: list[str], section_start: int, section_end: int, start_pos: Pos, end_pos: Pos) -> int:
    neighbourg_4 = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    queue = deque([(start_pos, 0)])
    vis: set = set()

    while queue:
        pos, step = queue.popleft()
        row, col = pos
        vis.add((row, col))
        if (row, col) == end_pos:
            return step

        for dx, dy in neighbourg_4:
            nx, ny = row + dx, col + dy
            if section_start < ny < section_end and region[nx][ny] != '#' and (nx, ny) not in vis:
                queue.append(((nx, ny), step + 1))
    return 0

def get_minimum_instruction(region: list[str], sections: Sections) -> int:
    return sum((
        bfs(region, start, end, get_pos_for_section(region, start, end, '@'), get_pos_for_section(region, start, end, 'S'))
        for start, end in sections
    ))

def part1(regions_and_sections: list[tuple[list[str], Sections]]) -> int:
    return prod([get_minimum_instruction(region, sections) for region, sections in regions_and_sections])

if __name__ == "__main__":
    with fileinput.input() as lines:
        data: str = "".join(lines)

    print(f'\nPart1 solution is {part1(parse(data))}')
