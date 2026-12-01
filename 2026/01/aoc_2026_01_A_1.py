# aoc_2026_01_A_1.py - Day 1: Dusty Shed - part 1
# Analyze your list of IDs. What do you get if you multiply together the three IDs which appear most often?
# https://adventofcode.com/2026/day/1


import math
from collections import Counter

from tools import time_it

# other imports

from pprint import pprint


DATA_PATH = './input_2026_01'

# other constants


# classes


def load_data(path: str) -> list[str]:
    with open(path) as f:
        return f.read().splitlines()


# other functions


test_data = '''
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
'''.strip().splitlines()


@time_it
def main(data_lines: list[str]) -> None:
    counts = Counter(int(el) for el in data_lines)
    sorted_counts = sorted(counts.items(), key=lambda x: x[1])
    top_3 = dict(sorted_counts[-3:])
    result = math.prod(top_3.keys())

    print(f'End result: {result}')


if __name__ == "__main__":
    main(load_data(DATA_PATH))
    # main(test_data)

    # using test_data:
    #   End result: 186276
    #   Finished 'main' in less than a millisecond
    # using input data:
    #   End result: 16309368
    #   Finished 'main' in less than a millisecond
