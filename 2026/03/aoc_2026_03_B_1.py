# aoc_2026_03_B_1.py - Day 3: Foggy Forest - part 2
# Analyze your map again. Allowing for rotated squares, how many squares does the map contain?
# https://adventofcode.com/2026/day/3


from aoc_2026_03_A_1 import (
    DATA_PATH,
    TREE,
    load_data,
    check_square,
)

from tools import time_it

# other imports

from pprint import pprint
from pathlib import Path


# other constants


# other functions
@time_it
def main(data_lines: list[str]) -> None:
    result = 0

    for y, line in enumerate(data_lines[:-1]):
        for x, char in enumerate(line[:-1]):
            if char == TREE:
                # find all other trees to the right and down of the one just found
                for y2 in range(y, len(data_lines)):
                    for x2 in range(x+1, len(data_lines[0])):
                        if data_lines[y2][x2] == TREE:
                            result += check_square(data_lines, x, y, x2 - x, y2 - y)

    print(f'End result: {result}')


if __name__ == "__main__":
    main(load_data(DATA_PATH))
    # for test_file in Path('.').glob('test_data/test_data_2_*.txt'):
    #     print(f'Test file: {test_file.name}')
    #     main(test_file.read_text().strip().splitlines())
    #     print('-' * 50)

    # using test_data_2_01_02.txt:
    #   End result: 1
    #   Finished 'main' in less than a millisecond
    # using test_data_2_01_03.txt:
    #   End result: 1
    #   Finished 'main' in less than a millisecond
    # using test_data_2_05_01.txt:
    #   End result: 5
    #   Finished 'main' in less than a millisecond
    # using test_data_2_06_01.txt:
    #   End result: 6
    #   Finished 'main' in less than a millisecond
    # using test_data_2_06_02.txt:
    #   End result: 6
    #   Finished 'main' in less than a millisecond
    # using test_data_2_196.txt:
    #   End result: 196
    #   Finished 'main' in 1 millisecond
    # using input data:
    #   End result: 1980
    #   Finished 'main' in 1 second
