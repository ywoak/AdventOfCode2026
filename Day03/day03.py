import fileinput
import re
import sys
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
    #print(validate_warped_square(trees, (0, 4), (6, 2)))
    squares = []
    for line, col in trees.items():
        for possible_ul in col:
            # get possible warped diagonals
            diagonals_to_check = get_possible_warped_diagonals(trees, line, possible_ul)
            for diagonal in diagonals_to_check:
                is_square, bl, ur = validate_warped_square_and_get_other_diagonal(trees, (line, possible_ul), diagonal, squares)
                if is_square :
                    print(f'It has been true (found a square) for ul: {line, possible_ul}, br: {diagonal}, with bl: {bl} and ur: {ur}')
                    squares.append({(line, possible_ul), diagonal, bl, ur})
    return len(squares)

def get_possible_warped_diagonals(trees: Positions, ul_line: int, ul_col: int) -> Points:
    return([(line, possible_br) for line, positions in trees.items() for possible_br in positions if line > ul_line])

def get_possible_diagonals(trees: Positions, ul_line: int, ul_col: int) -> Points:
    return([(line, possible_br) for line, positions in trees.items() for possible_br in positions if line > ul_line and possible_br > ul_col])


def validate_warped_square_and_get_other_diagonal(trees: Positions, ul: Point, br: Point, squares: list[set]) -> tuple[bool, Point, Point]:
    if ul == br: return False, (0, 0), (0, 0) # Safeguard against singleton

    br_line, br_col = br
    ul_line, ul_col = ul
    ecart_col = br_col - ul_col
    ecart_line = br_line - ul_line

    if abs(ecart_line + ecart_col) % 2 != 0 : return False, (0, 0), (0, 0)
    
    bl_line_no_ceil = ul_line + ecart_line / 2 + ecart_col / 2
    if bl_line_no_ceil < 0: return False, (0, 0), (0, 0)
    bl_line = ceil(bl_line_no_ceil)

    bl_col = ul_col + ecart_col / 2 - ecart_line / 2
    if bl_col < 0: return False, (0, 0), (0, 0)
    bl_col = ceil(bl_col)

    ur_line = ul_line + ecart_line / 2 - ecart_col / 2
    if ur_line < 0: return False, (0, 0), (0, 0)
    ur_line = ceil(ur_line)

    ur_col = ul_col + ecart_col / 2 + ecart_line / 2
    if ur_col < 0: return False, (0, 0), (0, 0)
    ur_col = ceil(ur_col)

    print(f'For {ul =}, {br =}, we have bl: {bl_line, bl_col}, ur: {ur_line, ur_col}')
    return (bl_line in trees and ur_line in trees and bl_line >= ul_line and ur_line >= ul_line and bl_col in trees[bl_line] and ur_col in trees[ur_line] and {ul, br, (bl_line, bl_col), (ur_line, ur_col)} not in squares, (bl_line, bl_col), (ur_line, ur_col))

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

    #print(f'Part1 solution is {part1(parse(data))}')
    print(f'Part2 solution is {part2(parse(data))}')
