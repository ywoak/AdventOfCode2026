import fileinput
import re
from collections import defaultdict

type Positions = defaultdict[int, list[int]]
type Point = tuple[int, int]
type Points = list[Point]

def parse(data: str) -> Positions:
    points: Positions = defaultdict(list)
    for index, line in enumerate(data.strip().splitlines()):
        for match in re.finditer(r'#', line):
            points[index].append(match.span()[0]) 
    return points

def part2(data: str) -> int:
    return 0

def get_possible_diagonals(trees: Positions, ul_line: int, ul_col: int) -> Points:
    return([(line, possible_br) for line, positions in trees.items() for possible_br in positions if line > ul_line and possible_br > ul_col])

def validate_square(trees: Positions, ul: Point, br: Point) -> bool:
    if ul == br: return False # Safeguard against singleton
    br_line, br_col = br
    ul_line, ul_col = ul
    ecart_col = br_col - ul_col
    ecart_line = br_line - ul_line
    return bool(ecart_line == ecart_col and ul_col + ecart_col in trees[ul_line] and br_col - ecart_col in trees[br_line])

def part1(trees: Positions) -> int:
    squares = set()
    for line, col in trees.items():
        for possible_ul in col:
            diagonals_to_check = get_possible_diagonals(trees, line, possible_ul)
            for diagonal in diagonals_to_check:
                if validate_square(trees, (line, possible_ul), diagonal):
                    squares.add(((line, possible_ul), diagonal))
    return len(squares)

if __name__ == "__main__":
    # Used to allow ipdb debugging by liberating the stdin
    with fileinput.input() as lines:
        data: str = "".join(lines)

    print(f'Part1 solution is {part1(parse(data))}')
    print(f'Part2 solution is {part2(data)}')
