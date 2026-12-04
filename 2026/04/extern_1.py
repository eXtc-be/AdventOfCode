# aoc_2026_04_B_1.py - Day 4: Perilous Pier - part 2
# Figure out the fewest number of instructions required to reprint each
# barcode in the list. What is the total number of required instructions?
# https://adventofcode.com/2026/day/4


from aoc_2026_04_A_1 import (
    DATA_PATH,
    load_data,
    test_data,
)

from tools import time_it

# other imports

from pprint import pprint


# other constants


# other functions


def find_shortest_sequence(target: str) -> int:
    for length in range(1, len(target)+1):
        # initialize a dict of sets
        groups = [set(target[i::length]) for i in range(length)]

        # get rid of wildcards
        for group in groups:
            group.discard('?')

        # check whether all groups are at most 1 character
        if all(len(group) <= 1 for group in groups):
            return length

    # if we get to here, something went terribly wrong, so we halt the program immediately
    assert False


@time_it
def main(data_lines: list[str]) -> None:
    result = 0

    for line in data_lines:
        result += find_shortest_sequence(line)

    print(f'End result: {result}')


if __name__ == "__main__":
    main(load_data(DATA_PATH))
    # main(test_data)

    # using test_data:
    #   End result: 16
    #   Finished 'main' in less than a millisecond
    # using input data:
    #   End result: 7874
    #   Finished 'main' in 37 milliseconds
    # using input data after some optimizations:
    #   End result: 7874
    #   Finished 'main' in 7 milliseconds
