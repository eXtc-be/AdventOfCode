# aoc_2026_06_B_1.py - Day 6: Obscured Airfield - part 2
# Once the lighting system is correctly positioned, what are the coordinates
# of the light with ID 2026?
# https://adventofcode.com/2026/day/6


from aoc_2026_06_A_1 import (
    DATA_PATH,
    load_data,
    test_data,
    construct_graph,
    find_graph_middle,
)

# other imports

from pprint import pprint
from tools import time_it
from dataclasses import dataclass, field
import math
from collections import defaultdict


@dataclass
class Coord:
    x: int
    y: int

    def __add__(self, other):
        return Coord(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Coord(self.x - other.x, self.y - other.y)


@dataclass
class Grid:
    size: Coord  # size of the grid
    _origin: Coord | None = None  # virtual coordinate for the origin

    def __post_init__(self):
        self.origin = Coord(0, 0) if self._origin is None else self._origin
        self._grid = [[0 for _ in range(self.size.x)] for _ in range(self.size.y)]

    def __getitem__(self, key: Coord) -> int:
        return self._grid[key.y - self.origin.y][key.x - self.origin.x]

    def __setitem__(self, key: Coord, value: int) -> None:
        self._grid[key.y - self.origin.y][key.x - self.origin.x] = value

    def __str__(self) -> str:
        x_coord_len = max(len(str(self.origin.x)), len(str(self.size.x + self.origin.x)))
        y_coord_len = max(len(str(self.origin.y)), len(str(self.size.y + self.origin.y)))
        node_len = max(len(str(el)) for line in self._grid for el in line)
        hor_len = max(x_coord_len, node_len)
        first_line = ' '.join(f'{x:{hor_len}}' for x in range(self.origin.x, self.size.x + self.origin.x))
        return (y_coord_len + 2) * ' ' + first_line + '\n' + '\n'.join(
            f'{(y + self.origin.y):{y_coord_len}}: '
            + ' '.join(f'{el:{hor_len}}' for el in line) for y, line in enumerate(self._grid)
        ) + '\n'

    def place_graph(self, graph: defaultdict) -> None:
        done = []

        # take the first corner node (one of 4 nodes with exactly 2 neighbors),
        # place it at the origin and add it to done
        node = [node for node in graph if len(graph[node]) == 2][0]
        self._grid[0][0] = node
        done.append(node)

        # take the first of the corner node's 2 neighbors and place it to the right of the corner node
        node = graph[node][0]
        self._grid[0][1] = node
        done.append(node)

        # fill the top row
        #  for each cell on the top row look at its neighbors
        #  and select the first (only?) one that is not in done and does not have 4 neighbors
        for x in range(2, self.size.x):
            node = self._grid[0][x-1]
            next_node = [neighbor for neighbor in graph[node] if neighbor not in done and len(graph[neighbor]) != 4][0]
            self._grid[0][x] = next_node
            done.append(next_node)

        # place nodes on the other rows
        #  for each cell on the grid look at its upper neighbor's neighbors
        #  and select the first (only?) one that is not in done
        for y in range(1, self.size.y):
            for x in range(self.size.x):
                upper_neighbor = self._grid[y-1][x]
                next_node = [neighbor for neighbor in graph[upper_neighbor] if neighbor not in done][0]
                self._grid[y][x] = next_node
                done.append(next_node)

    def find_node(self, node: int) -> Coord:
        for y, line in enumerate(self._grid):
            for x, el in enumerate(line):
                if el == node:
                    return Coord(x + self.origin.x, y + self.origin.y)
        raise ValueError(f'node {node} not found')

    def flip_grid_hor(self) -> None:
        self._grid = [line[::-1] for line in self._grid]

    def rotate_grid_90(self) -> None:
        self._grid = list(zip(*self._grid[::-1]))


# other functions


@time_it
def main(
        data_lines: list[str],
        id1_loc: Coord,
        target_id: int
) -> None:
    graph = construct_graph(data_lines)

    # create a grid that is large enough to hold all nodes:
    #  assuming the grid is a square, each dimension is the square root of the number of nodes in the graph
    dim = int(math.sqrt(len(graph)))
    grid = Grid(Coord(dim, dim))

    # untangle the graph and place all nodes on the grid
    grid.place_graph(graph)
    # print(grid)

    # flip the grid horizontally
    grid.flip_grid_hor()
    # print(grid)

    # rotate the grid 90 degrees clockwise
    grid.rotate_grid_90()
    # print(grid)

    # transform the grid
    grid.origin = id1_loc - grid.find_node(1)

    print(grid)

    result = grid.find_node(target_id)

    print(f'End result: {result.x}, {result.y}')


if __name__ == "__main__":
    main(load_data(DATA_PATH), Coord(47, 30), 2026)
    # main(test_data, Coord(11, 20), 7)

    # # test place_graph with 4x4 grid
    # grid = Grid(Coord(4, 4))
    # graph = defaultdict(list)
    # graph[1] = [2, 5]
    # graph[2] = [1, 6, 3]
    # graph[3] = [2, 7, 4]
    # graph[4] = [3, 8]
    # graph[5] = [1, 6, 9]
    # graph[6] = [2, 5, 7, 10]
    # graph[7] = [3, 6, 8, 11]
    # graph[8] = [4, 7, 12]
    # graph[9] = [5, 10, 13]
    # graph[10] = [6, 9, 11, 14]
    # graph[11] = [7, 10, 12, 15]
    # graph[12] = [8, 11, 16]
    # graph[13] = [9, 14]
    # graph[14] = [10, 13, 15]
    # graph[15] = [11, 14, 16]
    # graph[16] = [12, 15]
    # grid.place_graph(graph)
    # print(grid)

    # using test_data:
    #   End result: 12, 22
    #   Finished 'main' in less than a millisecond
    # using input data:
    #   End result: 31,47 (no space!)
    #   Finished 'main' in 69 milliseconds
