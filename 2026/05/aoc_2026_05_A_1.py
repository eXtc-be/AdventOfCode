# aoc_2026_05_A_1.py - Day 5: Rhythmic Factory - part 1
# Considering just the buttons on the Elves' fancy microwave, what is the sum
# of every number reachable in at most three button presses?
# https://adventofcode.com/2026/day/5


from tools import time_it

# other imports

from abc import ABC
from dataclasses import dataclass
from re import compile
from itertools import product


DATA_PATH = './input_2026_05'

# other constants
NOP = compile(r'\[nop]')
DIGIT = compile(r'\[(\d+)]')
MULTIPLY = compile(r'\[\*(\d+)]')
DIVIDE = compile(r'\[/(\d+)]')
SWAP = compile(r'\[(\d+)->(\d+)]')
OCTAL = compile(r'\[oct]')
BACKSPACE = compile(r'\[bksp]')


# classes

class Button(ABC):
    def do_calc(self, display: int) -> int:
        pass


@dataclass
class NopButton(Button):
    def do_calc(self, display: int) -> int:
        return display


@dataclass
class DigitButton(Button):
    digit: int

    def do_calc(self, display: int) -> int:
        return self.digit if display == 0 else int(str(display) + str(self.digit))


@dataclass
class MultiplyButton(Button):
    digit: int

    def do_calc(self, display: int) -> int:
        return display * self.digit


@dataclass
class DivideButton(Button):
    digit: int

    def do_calc(self, display: int) -> int:
        return display // self.digit


@dataclass
class SwapButton(Button):
    digit_1: int
    digit_2: int

    def do_calc(self, display: int) -> int:
        return int(str(display).replace(str(self.digit_1), str(self.digit_2)))


@dataclass
class OctalButton(Button):
    def do_calc(self, display: int) -> int:
        return int(oct(display)[2:])


@dataclass
class BackspaceButton(Button):
    def do_calc(self, display: int) -> int:
        return int(str(display)[:-1]) if len(str(display)) > 1 else 0


@dataclass
class Microwave:
    display: int = 0
    button_string: str = ''

    def __post_init__(self):
        self.buttons: list[Button] = []

        for button_string in self.button_string.split():
            if match := NOP.match(button_string):
                self.buttons.append(NopButton())
            elif match := DIGIT.match(button_string):
                self.buttons.append(DigitButton(int(match.group(1))))
            elif match := MULTIPLY.match(button_string):
                self.buttons.append(MultiplyButton(int(match.group(1))))
            elif match := DIVIDE.match(button_string):
                self.buttons.append(DivideButton(int(match.group(1))))
            elif match := SWAP.match(button_string):
                self.buttons.append(SwapButton(int(match.group(1)), int(match.group(2))))
            elif match := OCTAL.match(button_string):
                self.buttons.append(OctalButton())
            elif match := BACKSPACE.match(button_string):
                self.buttons.append(BackspaceButton())
            else:
                raise ValueError(f'unknown button "{button_string}"')


def load_data(path: str) -> str:
    with open(path) as f:
        return f.read().splitlines()[0]


# other functions


test_data = '[9] [*9] [/2] [1->9] [oct] [bksp]'


@time_it
def main(data: str) -> None:
    results = set()

    microwave = Microwave(button_string='[nop] ' + data)

    for combo in product(microwave.buttons, repeat=3):
        microwave.display = 0

        for button in combo:
            microwave.display = button.do_calc(microwave.display)

        results.add(microwave.display)

    print(f'All generated numbers: {', '.join(str(result) for result in sorted(results))}')
    print(f'End result: {sum(results)}')


if __name__ == "__main__":
    main(load_data(DATA_PATH))
    # main(test_data)

    # using test_data:
    #   End result: 4268
    #   Finished 'main' in less than a millisecond
    # using input data:
    #   End result: 25445
    #   Finished 'main' in 1 millisecond
