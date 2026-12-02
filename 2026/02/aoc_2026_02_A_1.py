# aoc_2026_02_A_1.py - Day 2: Fulminating Farmland - part 1
# Starting at a red waypoint, what distance would the program cause the robot to travel?
# https://adventofcode.com/2026/day/2


from tools import time_it

# other imports

from pprint import pprint
from itertools import cycle


DATA_PATH = './input_2026_02'

# other constants


# classes


def load_data(path: str) -> list[str]:
    with open(path) as f:
        return f.read().splitlines()


# other functions


test_data = '''
obbvb
roygbv
vbgyor
vvvvvv
'''.strip().splitlines()

waypoint_base = 'roygbv'
waypoints = cycle(waypoint_base)


def execute_program(program: str) -> int:
    result = 0

    current = next(waypoints)

    for point in program:
        current = next(waypoints)
        result += 1
        while point != current:
            current = next(waypoints)
            result += 1

    return result


@time_it
def main(data: str) -> None:
    result = execute_program(data)

    print(f'End result: {result}')


if __name__ == "__main__":
    main(load_data(DATA_PATH)[0])
    # main(test_data[0])
    # main(test_data[1])
    # main(test_data[2])
    # main(test_data[3])

    # using test_data[0]:
    #   End result: 16
    #   Finished 'main' in less than a millisecond
    # using test_data[1]:
    #   End result: 11
    #   Finished 'main' in less than a millisecond
    # using test_data[2]:
    #   End result: 30
    #   Finished 'main' in less than a millisecond
    # using test_data[3]:
    #   End result: 35
    #   Finished 'main' in less than a millisecond
    # using input data:
    #   End result: 3865
    #   Finished 'main' in less than a millisecond
