# aoc_2025_11_B_1.py - Day 11: Reactor - part 2
# Find all the paths that lead from svr to out. How many of those paths visit both dac and fft?
# https://adventofcode.com/2025/day/11
# recursive DFS counting all paths going through dac and ffs, with memoization

from aoc_2025_11_A_1 import (
    DATA_PATH,
    load_data,
    create_devices,
    Device,
)

from tools import time_it

# other imports
from pprint import pprint
from functools import cache


# other constants
START = 'svr'
END = 'out'

VERBOSE = 100_000


# other functions
@cache
def get_paths(devices: tuple[Device], start: str, dac: bool = False, fft: bool = False) -> int:

    dac = dac or start == 'dac'
    fft = fft or start == 'fft'

    if start == END:
        if dac and fft:
            return 1
        else:
            return 0
    else:
        device = [device for device in devices if device.name == start][0]
        return sum(get_paths(devices, neighbour, dac, fft) for neighbour in device.connections)


test_data = '''
svr: aaa bbb
aaa: fft
fft: ccc
bbb: tty
tty: ccc
ccc: ddd eee
ddd: hub
hub: fff
eee: dac
dac: fff
fff: ggg hhh
ggg: out
hhh: out
'''.strip().splitlines()


@time_it
def main(data_lines: list[str]) -> None:
    devices = create_devices(data_lines)
    start = [device for device in devices if device.name == START][0]

    result = get_paths(tuple(devices), start.name)

    print(f'End result: {result}')


if __name__ == "__main__":
    main(load_data(DATA_PATH))
    # main(test_data)

    # using test_data:
    #   End result: 2
    #   Finished 'main' in less than a millisecond
    # using input data:
    #   End result: 377452269415704
    #   Finished 'main' in 272 milliseconds
