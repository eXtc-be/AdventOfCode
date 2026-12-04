# aoc_2026_04_B_1.py - Day 4: Perilous Pier - part 2
# What is the fewest number of instructions required to reprint the single giant barcode?
# https://adventofcode.com/2026/day/4


from aoc_2026_04_A_1 import (
    DATA_PATH,
    load_data,
)

from extern_1 import find_shortest_sequence

from tools import time_it

# other imports

from pprint import pprint


# other constants


# other functions


test_data = '''
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
'''.strip().splitlines()


@time_it
def main(data_lines: list[str]) -> None:
    result = find_shortest_sequence(''.join(data_lines))
    # your code

    print(f'End result: {result}')


if __name__ == "__main__":
    main(load_data(DATA_PATH))
    # main(test_data)

    # using test_data:
    #   End result: 16
    #   Finished 'main' in less than a millisecond
    # using input data:
    #   End result: 1772
    #   Finished 'main' in 1 second
