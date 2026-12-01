# aoc_2026_01_B_1.py - Day 1: Dusty Shed - part 2
# Analyze your list of IDs. What do you get if you multiply together the three IDs which appear most often?
# https://adventofcode.com/2026/day/1


import math
from collections import Counter

from aoc_2026_01_A_1 import (
    DATA_PATH,
    load_data,
    test_data,
)

from tools import time_it

# other imports

from pprint import pprint


# other constants


# other functions


@time_it
def main(data_lines: list[str]) -> None:
    counts = Counter(int(el) for el in data_lines)
    sorted_counts = sorted(counts.items(), key=lambda x: x[1])
    bottom_3 = dict(sorted_counts[:3])
    result = math.prod(bottom_3.keys())

    print(f'End result: {result}')


if __name__ == "__main__":
    main(load_data(DATA_PATH))
    # main(test_data)

    # using test_data:
    #   End result: 193050
    #   Finished 'main' in less than a millisecond
    # using input data:
    #   End result: 60294190
    #   Finished 'main' in less than a millisecond
