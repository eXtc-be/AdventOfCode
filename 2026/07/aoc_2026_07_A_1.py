# aoc_2026_07_A_1.py - Day 7: Lava Flows - part 1
# As he hands you the document from the inside of his hat, the Elf warns you t
# o be careful; there are a lot of extra unrelated instructions in there for
# non-shovel things. What are the coordinates of the SHOVEL?
# https://adventofcode.com/2026/day/7


from tools import time_it

# other imports

from pprint import pprint
from dataclasses import dataclass, field
from abc import ABC

DATA_PATH = './input_2026_07'

# other constants


# classes
@dataclass
class Coord:
    x: int
    y: int

    def __add__(self, other):
        return Coord(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Coord(self.x - other.x, self.y - other.y)

    def __neg__(self):
        return Coord(-self.x, -self.y)

    def __floordiv__(self, other):
        if isinstance(other, int):
            return Coord(self.x // other, self.y // other)
        else:
            return None


@dataclass
class Location(ABC):
    name: str
    location: Coord | None

    def set_relatives(self, *args, **kwargs):
        pass

    def calc_location(self):
        pass


@dataclass
class KnownLocation(Location):
    def set_relatives(self, others: list[Location]):
        pass


@dataclass
class RelativeLocation(Location):
    relative_to: Location | str | None
    relative_location: Coord

    def set_relatives(self, others: list[Location]):
        if isinstance(self.relative_to, str):
            candidates = [other for other in others if other.name == self.relative_to]
            self.relative_to = candidates[0] if candidates else self.relative_to

    def calc_location(self):
        if not isinstance(self.relative_to, str) and self.relative_to.location is not None:
            self.location = self.relative_to.location + self.relative_location
            print(f'{self.name}.location = {self.location}')


@dataclass
class BetweenLocation(Location):
    between_1: Location | str | None
    between_2: Location | str | None

    def set_relatives(self, others: list[Location]):
        if isinstance(self.between_1, str):
            candidates = [other for other in others if other.name == self.between_1]
            self.between_1 = candidates[0] if candidates else self.between_1
        if isinstance(self.between_2, str):
            candidates = [other for other in others if other.name == self.between_2]
            self.between_2 = candidates[0] if candidates else self.between_2

    def calc_location(self):
        if (not isinstance(self.between_1, str) and self.between_1.location is not None
                and not isinstance(self.between_2, str) and self.between_2.location is not None):
            self.location = (self.between_1.location + self.between_2.location) // 2
            print(f'{self.name}.location = {self.location}')


def load_data(path: str) -> list[str]:
    with open(path) as f:
        return f.read().splitlines()


# other functions
def get_locations(instructions: list[str]) -> list[Location]:
    locations = []

    for instruction in instructions:
        if 'at' in instruction:
            parts = instruction.split()
            locations.append(KnownLocation(
                name=parts[0],
                location=Coord(*(int(coord) for coord in parts[-1].split(','))),
            ))
        elif 'from' in instruction:
            parts = instruction.split()
            locations.append(RelativeLocation(
                name=parts[0],
                location=None,
                relative_to=parts[-1],
                relative_location=Coord(*(int(coord) for coord in parts[2].split(','))),
            ))
        elif 'between' in instruction:
            parts = instruction.split()
            locations.append(BetweenLocation(
                name=parts[0],
                location=None,
                between_1=parts[-3],
                between_2=parts[-1],
            ))
        else:
            raise ValueError(f'unknown instruction "{instruction}"')

    return locations


test_data = '''
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
'''.strip().splitlines()


@time_it
def main(data_lines: list[str]) -> None:
    locations = get_locations(data_lines)

    for location in locations:
        location.set_relatives(locations)

    shovel = [location for location in locations if location.name == 'SHOVEL'][0]

    while shovel.location is None:
        for location in locations:
            if location.location is None:
                location.calc_location()

    print(f'End result: {shovel.location.x},{shovel.location.y}')


if __name__ == "__main__":
    main(load_data(DATA_PATH))
    # main(test_data)

    # using test_data:
    #   End result: 10185,13797
    #   Finished 'main' in less than a millisecond
    # using input data:
    #   End result: 19385,14297
    #   Finished 'main' in 46 milliseconds
