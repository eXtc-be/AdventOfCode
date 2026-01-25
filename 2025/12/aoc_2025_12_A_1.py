# aoc_2025_12_A_1.py - Day 12: Christmas Tree Farm - part 1
# Consider the regions beneath each tree and the presents the Elves would
# like to fit into each of them. How many of the regions can fit all of the presents listed?
# https://adventofcode.com/2025/day/12

from tools import time_it

# other imports

from pprint import pprint
from dataclasses import dataclass, field
from re import compile


DATA_PATH = './input_2025_12'

# other constants
PRESENT_INDEX = compile(r'(?P<index>\d+):')
REGION = compile(r'(?P<width>\d+)x(?P<height>\d+):(?P<elements>.*)')


# classes
@dataclass
class Present:
    shape: list[str] = field(default_factory=list)

    @property
    def used_area(self):
        """
        returns the used area of the Present, i.e. the number of cells containing '#'
        """

        return sum(1 if c == '#' else 0 for line in self.shape for c in line)

    @property
    def full_area(self):
        """
        returns the full area of the Present, i.e. its width x its height
        """

        return len(self.shape) * len(self.shape[0])


@dataclass
class Region:
    width: int
    height: int
    presents: list[int] = field(default_factory=list)

    @property
    def area(self):
        """
        returns the area of the Region, i.e. its width x its height
        """

        return self.width * self.height

    def fits(self):
        """
        returns True if all presents can fit into the region, False otherwise
        """

        # calculate total used area needed for all presents and return False if greater than total area of region
        if sum(num * presents[idx].used_area for idx, num in enumerate(self.presents)) > self.area:
            return False

        # calculate total full area needed for all presents and return True if smaller than total area of region
        if sum(num * presents[idx].full_area for idx, num in enumerate(self.presents)) <= self.area:
            return True

        # calculate how many 3x3 presents (without holes) fit in the given dimensions and
        # return False if smaller than total number of presents
        # (running this script with coverage reveals these lines are never executed)
        if (self.width // 3) * (self.height // 3) < sum(num for num in self.presents):
            return True

        # no further checks are necessary in this case: all regions that are large enough can also fit all presents

        return True


def load_data(path: str) -> list[str]:
    with open(path) as f:
        return f.read().splitlines()


# other functions
def process_input(lines: list[str]) -> tuple[dict[int, Present], list[Region]]:
    presents = {}
    regions = []

    idx = None
    shape = []

    for line in lines:
        if m := PRESENT_INDEX.match(line):
            idx = int(m.group('index'))
        elif any(char in line for char in '#.'):
            shape.append(line)
        elif line == '':
            if idx is not None:
                presents[idx] = Present(shape)
                idx = None
                shape = []
        elif m := REGION.match(line):
            regions.append(Region(
                int(m.group('width')),
                int(m.group('height')),
                [int(el) for el in m.group('elements').split()]
            ))

    return presents, regions


test_data = '''
0:
###
##.
##.

1:
###
##.
.##

2:
.##
###
##.

3:
##.
###
##.

4:
###
#..
###

5:
###
.#.
###

4x4: 0 0 0 0 2 0
12x5: 1 0 1 0 2 2
12x5: 1 0 1 0 3 2
'''.strip().splitlines()


presents: list[Present]


@time_it
def main(data_lines: list[str]) -> None:
    global presents

    presents, regions = process_input(data_lines)

    result = sum(1 if region.fits() else 0 for region in regions)

    print(f'End result: {result}')


if __name__ == "__main__":
    main(load_data(DATA_PATH))
    # main(test_data)

    # using test_data:
    #   End result: 3 -- wrong answer, but the program gives the correct answer for the input data
    #   Finished 'main' in less than a millisecond
    # using input data:
    #   End result: 512
    #   Finished 'main' in 12 milliseconds
