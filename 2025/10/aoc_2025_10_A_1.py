# aoc_2025_10_A_1.py - Day 10: Factory - part 1
# Analyze each machine's indicator light diagram and button wiring
# schematics. What is the fewest button presses required to correctly
# configure the indicator lights on all the machines?
# https://adventofcode.com/2025/day/10

from tools import time_it

# other imports

from pprint import pprint
from dataclasses import dataclass, field
from itertools import combinations
from enum import Enum, auto
import re


DATA_PATH = './input_2025_10'

# other constants
MACHINE = re.compile(r'\[(?P<lights>[.#]+)\]\s*(?P<buttons>(?:\([0-9,]+\)\s*)+)\s*\{(?P<joltages>[0-9,]+)\}')


# classes
class Mode(Enum):
    lights = auto()
    joltages = auto()


@dataclass
class Button:
    wiring: list[int] = field(default_factory=list)

    def __hash__(self):
        return hash(tuple(self.wiring))


@dataclass
class Machine:
    target_l: list[bool] = field(default_factory=list)
    buttons: list[Button] = field(default_factory=list)
    target_j: list[int] = field(default_factory=list)
    lights: list[bool] = field(default_factory=list)
    joltages: list[int] = field(default_factory=list)

    def __post_init__(self):
        self._reset_lights_()
        self._reset_joltages_()

    def _reset_lights_(self):
        self.lights = [False for i in range(len(self.target_l))]

    def _reset_joltages_(self):
        self.joltages = [0 for i in range(len(self.target_j))]

    def push_button(self, idx: int, mode: Mode = Mode.lights):
        if mode == Mode.lights:
            self.lights = [
                not self.lights[i]
                if i in self.buttons[idx].wiring else self.lights[i]
                for i in range(len(self.lights))
            ]
        elif mode == Mode.joltages:
            self.joltages = [
                self.joltages[i] + (1 if i in self.buttons[idx].wiring else 0)
                for i in range(len(self.joltages))
            ]
        else:
            raise ValueError(f'unknown mode: {mode}')

    def find_combo_lights(self) -> int | None:
        for i in range(1, len(self.buttons) + 1):
            for combo in combinations(range(len(self.buttons)), i):
                for button in combo:
                    self.push_button(button)
                if self.lights == self.target_l:
                    return i
                self._reset_lights_()
        return None


def load_data(path: str) -> list[str]:
    with open(path) as f:
        return f.read().splitlines()


# other functions
def create_machines(lines: list[str]) -> list[Machine]:
    machines = []

    for line in lines:
        match = MACHINE.match(line)
        lights = [char == '#' for char in match.group('lights').strip('[]]')]
        buttons = [
            Button([int(val) for val in button.strip('()').split(',')])
            for button in match.group('buttons').split()
        ]
        joltages = [int(val) for val in match.group('joltages').strip('{}').split(',')]
        machine = Machine(lights, buttons, joltages)
        machines.append(machine)

    return machines


test_data = '''
[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}
'''.strip().splitlines()


@time_it
def main(data_lines: list[str]) -> None:
    machines = create_machines(data_lines)

    result = 0

    for machine in machines:
        r = machine.find_combo_lights()
        result += r if r else 0

    print(f'End result: {result}')


if __name__ == "__main__":
    main(load_data(DATA_PATH))
    # main(test_data)

    # using test_data:
    #   End result: 7
    #   Finished 'main' in less than a millisecond
    # using input data:
    #   End result: 578
    #   Finished 'main' in 115 milliseconds
