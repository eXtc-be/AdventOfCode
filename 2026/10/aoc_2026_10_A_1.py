# aoc_2026_10_A_1.py - Day 10: Icy Expanse - part 1
# For each region, determine the minimum number of instructions required to move every robot in that region into its own shelter. What do you get if you multiply these values together?
# https://adventofcode.com/2026/day/10


from tools import time_it

# other imports

from pprint import pprint


DATA_PATH = './input_2026_10'

# other constants


# classes


def load_data(path: str) -> list[str]:
    with open(path) as f:
        return f.read().splitlines()


# other functions


test_data = '''
<testdata>
<testdata>
<testdata>
'''.strip().splitlines()


@time_it
def main(data_lines: list[str]) -> None:
    result = 0

    # your code

    print(f'End result: {result}')


if __name__ == "__main__":
    # main(load_data(DATA_PATH))
    main(test_data)

    # using test_data:
    #   End result: xxx
    #   Finished 'main' in xxx
    # using input data:
    #   End result: xxx
    #   Finished 'main' in xxx
