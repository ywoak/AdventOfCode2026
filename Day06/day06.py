import fileinput
from collections import defaultdict, deque
from math import ceil

type Id = int
type Lights = dict[Id, set[Id]]
type Path = list[Id]
type Paths = list[tuple[Id, Path]]
type Corners = list[Id]
type Borders = list[Path]

def part2(data: str) -> int:
    return 0

def parse(data: str) -> Lights:
    d = defaultdict(set)
    for line in data.strip().splitlines():
        id, ids = line.split('-')
        lights = ids.strip().split(',')
        for light in lights:
            d[id].add(light)
            d[light].add(id)
    return d

def get_corners(data: Lights) -> Corners:
    corners = []
    for k, v in data.items():
        if len(v) == 2: corners.append(k)
    return corners

def get_borders(data: Lights, corners: Corners) -> Borders:
    rows = []
    found_corners = set()

    for corner in corners:
        if corner not in found_corners: # Do borders only for 2 corners
            found_corners.add(corner)
            for dir in data[corner]: # One corner = two borders
                corner_not_reached = True
                row = [corner, dir]
                current = dir
                while corner_not_reached:
                    for pn in data[current]:
                        length = len(data[pn])
                        if length in [2, 3] and pn not in row: # 3 for line, 2 for corner
                            row.append(pn)
                            current = pn
                            if length == 2: corner_not_reached = False
                found_corners.add(current)
                rows.append(row)
    return rows

def bfs(lights: Lights, start: Id, vis: set[int], m_pos: int) -> Paths:
    paths = []
    queue = deque([(start, [])])
    while (queue):
        current, path = queue.popleft()
        path.append(current)
        if len(path) == m_pos:
            paths.append((current, [id for id in path]))
        else:
            for neighbourg in lights[current]:
                if neighbourg not in vis:
                    queue.append((neighbourg, [id for id in path]))
                    vis.add(neighbourg)
    return paths

def part1(lights: Lights) -> Id:
    '''
    1. I parse each light and which other light it is connected
    2. I retrieve every corner, based on the fact that they have 2 neighbourg
    3. With the 2 opposites corner i trace the 4 border, they have 3 neighbourg
    4. On each border i go from the middle, and explore half of the length
    5. The intersection of the 4 (3 only needed really) side on half the travel distance possible must be the middle
    '''
    corners: Corners = get_corners(lights)
    borders = get_borders(lights, corners)
    m_pos = ceil(len(borders[0]) / 2)

    # to refacto, i'm not really using this data structure given what i'm doing below on total_paths
    total_paths = []
    for border in borders:
        total_paths.append(bfs(lights, border[m_pos - 1], {id for ids in borders for id in ids}, m_pos))

    # to refacto, i wanted a reduce to that and the intersection as an accumulator
    middles = []
    for paths in total_paths:
        middle = set()
        for r, _ in paths:
            middle.add(r)
        middles.append(middle)

    # to refacto, i wanted an int
    for r in set.intersection(*middles):
        ret = r

    return ret

#def custom_fn(e1, e2):
#    print(f'e1: {e1}, e2: {e2}')
#    s1, s2 = {r for t in e1 for r, _ in t}, {r for t in e2 for r, _ in t}
#    print(s1 & s2)
#    return s1 & s2

if __name__ == "__main__":
    with fileinput.input() as lines:
        data: str = "".join(lines)

    print(f'Part1 solution is {part1(parse(data))}')
    print(f'Part2 solution is {part2(data)}')
