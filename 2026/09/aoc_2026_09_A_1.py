# aoc_2026_09_A_1.py - Day 09: Peaceful Parlor - part 1
# Deduce the shapes of as many damaged traces as you can on the soft serve
# machine's mainboard. How many microseconds would it take to print a
# partially-repaired mainboard with as many traces as you can deduce?
# https://adventofcode.com/2026/day/9


from tools import time_it

# other imports

from pprint import pprint
from pathlib import Path
from dataclasses import dataclass
from enum import Enum, auto

DATA_PATH = './input_2026_09'


# classes
class Trace(Enum):
    OBSTRUCTION = auto()    # '#'
    DAMAGED = auto()        # '.'
    VERTICAL = auto()       # '|'
    HORIZONTAL = auto()     # '-'
    DR = auto()             # 'F'
    DL = auto()             # '7'
    UR = auto()             # 'L'
    UL = auto()             # 'J'


@dataclass
class Coord:
    x: int
    y: int

    def __add__(self, other):
        return Coord(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Coord(self.x - other.x, self.y - other.y)

    def __neg__(self):
        return Coord(-self.x, -self.y)

    def __hash__(self) -> int:
        return hash((self.x, self.y))


@dataclass
class Grid:
    size: Coord  # size of the grid
    data: list[list[Trace]] | None = None
    chars: dict[Trace, str] | None = None
    print_coords: bool = True
    exclude: Trace = Trace.DAMAGED

    def __post_init__(self):
        self.chars = TRACE_I if self.chars is None else self.chars
        if self.data:
            self._grid = self.data
        else:
            self._grid = [['.' for _ in range(self.size.x)] for _ in range(self.size.y)]

    def __getitem__(self, key: Coord) -> Trace:
        if 0 <= key.x < self.size.x and 0 <= key.y < self.size.y:
            return self._grid[key.y][key.x]
        else:
            return Trace.OBSTRUCTION

    def __setitem__(self, key: Coord, value: Trace) -> None:
        if 0 <= key.x < self.size.x and 0 <= key.y < self.size.y:
            self._grid[key.y][key.x] = value

    def __str__(self, ) -> str:
        x_coord_len = 0
        y_coord_len = 0

        node_len = max(len(str(self.chars[el])) for line in self._grid for el in line)

        if self.print_coords:
            x_coord_len = len(str(self.size.x - 1))
            y_coord_len = len(str(self.size.y - 1))

        hor_len = max(x_coord_len, node_len)
        hor_len += 1 if hor_len > 1 and self.print_coords else 0

        first_line = ((y_coord_len + 2) * ' '
                      + ''.join(f'{x:{hor_len}}' for x in range(self.size.x)) + '\n') \
            if self.print_coords else ''

        return first_line + '\n'.join(
            (f'{y:{y_coord_len}}: ' if self.print_coords else '')
            + ''.join(f'{self.chars[el]:>{hor_len}}' for el in line) for y, line in enumerate(self._grid)
        ) + '\n'

    def __len__(self) -> int:
        return len([trace for line in self._grid for trace in line if trace != self.exclude])


# other constants
TRACE = {
    '#': Trace.OBSTRUCTION,
    '.': Trace.DAMAGED,
    '|': Trace.VERTICAL,
    '-': Trace.HORIZONTAL,
    'F': Trace.DR,
    '7': Trace.DL,
    'L': Trace.UR,
    'J': Trace.UL,
}  # translation dictionary from char to Trace

TRACE_I = {v: k for k, v in TRACE.items()}  # translation dictionary from Trace to char

TRACE_I_G = {
    Trace.OBSTRUCTION: '█',
    Trace.DAMAGED: '▫',
    Trace.VERTICAL: '│',
    Trace.HORIZONTAL: '─',
    Trace.DR: '┌',
    Trace.DL: '┐',
    Trace.UR: '└',
    Trace.UL: '┘',
}  # fancy ('graphical') translation dictionary from Trace to char

TIMES = {
    Trace.OBSTRUCTION: 0,
    Trace.DAMAGED: 0,
    Trace.VERTICAL: 2,
    Trace.HORIZONTAL: 3,
    Trace.DR: 5,
    Trace.DL: 7,
    Trace.UR: 11,
    Trace.UL: 13,
}  # how long each trace takes to print

DIRECTIONS = {
    'r': Coord(1, 0),
    'd': Coord(0, 1),
    'l': Coord(-1, 0),
    'u': Coord(0, -1),
}


def load_data(path: str) -> list[str]:
    with open(path) as f:
        return f.read().splitlines()


# other functions
def fill_board(board: Grid) -> None:  # in-place update
    # setup lists of conditions for determining traces
    v_straight_block_l = [TRACE[el] for el in '#|7J']
    v_straight_block_r = [TRACE[el] for el in '#|FL']
    h_straight_block_u = [TRACE[el] for el in '#-LJ']
    h_straight_block_d = [TRACE[el] for el in '#-F7']

    v_straight_u = [TRACE[el] for el in '|F7']
    v_straight_d = [TRACE[el] for el in '|LJ']
    h_straight_l = [TRACE[el] for el in '-FL']
    h_straight_r = [TRACE[el] for el in '-7J']

    v_corner_block_u = [TRACE[el] for el in '#-LJ']
    v_corner_block_d = [TRACE[el] for el in '#-F7']
    h_corner_block_l = [TRACE[el] for el in '#|7J']
    h_corner_block_r = [TRACE[el] for el in '#|FL']

    v_corner_u = [TRACE[el] for el in '|F7']
    v_corner_d = [TRACE[el] for el in '|LJ']
    h_corner_l = [TRACE[el] for el in '-FL']
    h_corner_r = [TRACE[el] for el in '-7J']

    while True:
        changed = 0

        for y in range(board.size.y):
            for x in range(board.size.x):
                trace = board[Coord(x, y)]

                if trace == Trace.DAMAGED:
                    neighbors = {loc: board[Coord(x, y) + neighbor] for loc, neighbor in DIRECTIONS.items()}
                    
                    if neighbors['l'] in v_straight_block_l and neighbors['r'] in v_straight_block_r:
                        board[Coord(x, y)] = TRACE['|']
                        changed += 1
                    elif neighbors['u'] in h_straight_block_u and neighbors['d'] in h_straight_block_d:
                        board[Coord(x, y)] = TRACE['-']
                        changed += 1
                    elif neighbors['u'] in v_straight_u and neighbors['d'] in v_straight_d:
                        board[Coord(x, y)] = TRACE['|']
                        changed += 1
                    elif neighbors['l'] in h_straight_l and neighbors['r'] in h_straight_r:
                        board[Coord(x, y)] = TRACE['-']
                        changed += 1
                    elif neighbors['l'] in h_corner_block_l and neighbors['u'] in v_corner_block_u:
                        board[Coord(x, y)] = TRACE['F']
                        changed += 1
                    elif neighbors['r'] in h_corner_block_r and neighbors['u'] in v_corner_block_u:
                        board[Coord(x, y)] = TRACE['7']
                        changed += 1
                    elif neighbors['l'] in h_corner_block_l and neighbors['d'] in v_corner_block_d:
                        board[Coord(x, y)] = TRACE['L']
                        changed += 1
                    elif neighbors['r'] in h_corner_block_r and neighbors['d'] in v_corner_block_d:
                        board[Coord(x, y)] = TRACE['J']
                        changed += 1
                    elif neighbors['r'] in h_corner_r and neighbors['d'] in v_corner_d:
                        board[Coord(x, y)] = TRACE['F']
                        changed += 1
                    elif neighbors['l'] in h_corner_l and neighbors['d'] in v_corner_d:
                        board[Coord(x, y)] = TRACE['7']
                        changed += 1
                    elif neighbors['r'] in h_corner_r and neighbors['u'] in v_corner_u:
                        board[Coord(x, y)] = TRACE['L']
                        changed += 1
                    elif neighbors['l'] in h_corner_l and neighbors['u'] in v_corner_u:
                        board[Coord(x, y)] = TRACE['J']
                        changed += 1

        if not changed:
            break

        # print(f'Changed: {changed}')
        # print(grid)


def calc_time(board: Grid) -> int:
    total_time = 0

    for y in range(board.size.y):
        for x in range(board.size.x):
            total_time += TIMES[board[Coord(x, y)]] * (1 + y + 1000 * x)

    return total_time


@time_it
def main(data_lines: list[str]) -> None:
    board = Grid(
        Coord(len(data_lines[0]), len(data_lines)),
        [[TRACE[c] for c in line] for line in data_lines],
        TRACE_I_G,
        False,
    )

    # print(grid)

    fill_board(board)

    print(board)

    print(f'End result: {calc_time(board)}')


if __name__ == "__main__":
    main(load_data(DATA_PATH))
    # # for test_file in list(Path('.').glob('test_data/test_data_*.txt'))[0:1]:
    # # for test_file in [list(Path('.').glob('test_data/test_data_*.txt'))[-1]]:
    # for test_file in Path('.').glob('test_data/test_data_*.txt'):
    #     print(f'Test file: {test_file.name}')
    #     main(load_data(test_file.as_posix()))
    #     print('-' * 50)

    # using test_data_01.txt:
    #   End result: 290521
    #   Finished 'main' in less than a millisecond
    # using test_data_02.txt:
    #   End result: 50104
    #   Finished 'main' in less than a millisecond
    # using test_data_03.txt:
    #   End result: 1853455
    #   Finished 'main' in 1 millisecond
    # using input data:
    #   End result: 7900614718
    #   Finished 'main' in 262 milliseconds
