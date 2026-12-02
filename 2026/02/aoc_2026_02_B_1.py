# aoc_2026_02_B_1.py - Day 2: Fulminating Farmland - part 2
# Starting at a red waypoint, what distance would the rearranged program cause the robot to travel?
# https://adventofcode.com/2026/day/2


from aoc_2026_02_A_1 import (
    DATA_PATH,
    load_data,
    waypoints,
    waypoint_base,
    execute_program,
)

from tools import time_it

# other imports

from pprint import pprint


# other constants


# other functions


test_data = '''
rybryb
vrvbvg
groovyyoyo
roygbvroygbvroygbv
'''.strip().splitlines()


@time_it
def main(data: str) -> None:
    new_program = ''
    way_point_shifted = waypoint_base[1:] + waypoint_base[0]
    # rearrange program for maximum run length
    for point in reversed(way_point_shifted):
        count = data.count(point)
        new_program += point * count

    print(f'New program: {new_program}')
    print(f'End result: {execute_program(new_program)}')


if __name__ == "__main__":
    main(load_data(DATA_PATH)[0])
    # main(test_data[0])
    # main(test_data[1])
    # main(test_data[2])
    # main(test_data[3])

    # using test_data[0]:
    #   End result: 32
    #   Finished 'main' in less than a millisecond
    # using test_data[1]:
    #   End result: 33
    #   Finished 'main' in less than a millisecond
    # using test_data[2]:
    #   End result: 55
    #   Finished 'main' in less than a millisecond
    # using test_data[3]:
    #   End result: 103
    #   Finished 'main' in less than a millisecond
    # using input data:
    #   End result: 6271
    #   Finished 'main' in less than a millisecond
