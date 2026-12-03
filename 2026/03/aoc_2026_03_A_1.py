# aoc_2026_03_A_1.py - Day 3: Foggy Forest - part 1
# Analyze your map of all the trees in the area. How many squares does the map contain?
# https://adventofcode.com/2026/day/3


from tools import time_it

# other imports

from pprint import pprint
from pathlib import Path


DATA_PATH = './input_2026_03'

# other constants
TREE = '#'


# classes


def load_data(path: str) -> list[str]:
    with open(path) as f:
        return f.read().splitlines()


# other functions
def check_square(data_lines: list[str], x: int, y: int, dx: int, dy: int) -> int:
    # validate coordinates
    if y + dx >= len(data_lines) or y + dx < 0:
        return 0
    if y + dy + dx >= len(data_lines) or y + dy + dx < 0:
        return 0
    if x - dy >= len(data_lines[0]) or x - dy < 0:
        return 0
    if x + dx - dy >= len(data_lines[0]) or x + dx - dy < 0:
        return 0

    # check bottom left and bottom right corners
    if data_lines[y + dx][x - dy] == TREE and data_lines[y + dy + dx][x + dx - dy] == TREE:
        return 1

    return 0


@time_it
def main(data_lines: list[str]) -> None:
    result = 0

    for y, line in enumerate(data_lines[:-1]):
        for x, char in enumerate(line[:-1]):
            if char == TREE:
                # find all other trees to the right of the one just found
                for x2, next_char in enumerate(line[x+1:], x+1):
                    if next_char == TREE:
                        result += check_square(data_lines, x, y, x2 - x, 0)

    print(f'End result: {result}')


if __name__ == "__main__":
    main(load_data(DATA_PATH))
    # for test_file in Path('.').glob('test_data/test_data_1_*.txt'):
    #     print(f'Test file: {test_file.name}')
    #     main(test_file.read_text().strip().splitlines())
    #     print('-' * 50)

    # using test_data_1_01_01.txt:
    #   End result: 1
    #   Finished 'main' in less than a millisecond
    # using test_data_1_01_02.txt:
    #   End result: 1
    #   Finished 'main' in less than a millisecond
    # using test_data_1_01_02.txt:
    #   End result: 1
    #   Finished 'main' in less than a millisecond
    # using test_data_1_01_03.txt:
    #   End result: 1
    #   Finished 'main' in less than a millisecond
    # using test_data_1_02_01.txt:
    #   End result: 2
    #   Finished 'main' in less than a millisecond
    # using test_data_1_02_02.txt:
    #   End result: 2
    #   Finished 'main' in less than a millisecond
    # using test_data_1_02_02.txt:
    #   End result: 2
    #   Finished 'main' in less than a millisecond
    # using test_data_1_02_03.txt:
    #   End result: 2
    #   Finished 'main' in less than a millisecond
    # using test_data_1_05_01.txt:
    #   End result: 5
    #   Finished 'main' in less than a millisecond
    # using test_data_1_0300_.txt1:
    #   End result: 30
    #   Finished 'main' in less than a millisecond
    # using input data:
    #   End result: 380
    #   Finished 'main' in 10 milliseconds
