import fileinput
import re
from collections import defaultdict
from math import ceil

type Positions = defaultdict[int, list[int]]
type Point = tuple[int, int]
type Points = list[Point]

def parse(data: str) -> Positions:
    points: Positions = defaultdict(list)
    for index, line in enumerate(data.strip().splitlines()):
        for match in re.finditer(r'#', line):
            points[index].append(match.span()[0]) 
    return points

def part2(trees: Positions) -> int:
    squares = []
    for ul_line, cols in trees.items():
        for ul_col in cols:
            for br_line, br_col in get_possible_warped_diagonals(trees, ul_line, ul_col):
                is_square, bl, ur = validate_warped_square_and_get_other_diagonal(trees, ul_line, ul_col, br_line, br_col, squares)
                if is_square: squares.append({(ul_line, ul_col), (br_line, br_col), bl, ur})
    return len(squares)

def get_possible_warped_diagonals(trees: Positions, ul_line: int, ul_col: int) -> Points:
    return([(line, possible_br) for line, positions in trees.items() for possible_br in positions if line > ul_line])

def get_possible_diagonals(trees: Positions, ul_line: int, ul_col: int) -> Points:
    return([(line, possible_br) for line, positions in trees.items() for possible_br in positions if line > ul_line and possible_br > ul_col])


def validate_warped_square_and_get_other_diagonal(trees: Positions, ul_line: int, ul_col: int, br_line: int, br_col: int, squares: list[set]) -> tuple[bool, Point, Point]:
    ecart_col = br_col - ul_col
    ecart_line = br_line - ul_line

    bl_line = ceil(ul_line + ecart_line / 2 + ecart_col / 2)
    bl_col = ceil(ul_col + ecart_col / 2 - ecart_line / 2)
    ur_line = ceil(ul_line + ecart_line / 2 - ecart_col / 2)
    ur_col = ceil(ul_col + ecart_col / 2 + ecart_line / 2)

    return \
        not abs(ecart_line + ecart_col) % 2 \
        and bl_line in trees \
        and ur_line in trees \
        and bl_col in trees[bl_line] \
        and ur_col in trees[ur_line] \
        and {(ul_line, ul_col), (br_line, br_col), (bl_line, bl_col), (ur_line, ur_col)} not in squares \
        , (bl_line, bl_col)\
        , (ur_line, ur_col)

def validate_square(trees: Positions, ul_line: int, ul_col: int, br_line: int, br_col: int) -> bool:
    return \
        (ul_line, ul_col) != (br_line, br_col) \
        and br_col - ul_col == br_line - ul_line \
        and br_col in trees[ul_line] \
        and ul_col in trees[br_line]

def part1(trees: Positions) -> int:
    return len({
        ((ul_line, ul_col), (br_line, br_col))
        for ul_line, cols in trees.items()
        for ul_col in cols
        for br_line, br_col  in get_possible_diagonals(trees, ul_line, ul_col)
        if validate_square(trees, ul_line, ul_col, br_line, br_col)
    })

if __name__ == "__main__":
    with fileinput.input() as lines:
        data: str = "".join(lines)

    trees = parse(data)
    print(f'Part1 solution is {part1(trees)}')
    print(f'Part2 solution is {part2(trees)}')
