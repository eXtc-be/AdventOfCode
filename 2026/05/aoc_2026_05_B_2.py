# aoc_2026_05_B_1.py - Day 5: Rhythmic Factory - part 2
# What is the sum of every number reachable in any number of button presses?
# https://adventofcode.com/2026/day/5
# BFS -- 'inspired by' (ok, copied from) https://github.com/salt-die/Advent-of-Code/blob/main/2026/day_05.py


from aoc_2026_05_A_1 import (
    DATA_PATH,
    load_data,
    test_data,
    Microwave,
)

from tools import time_it

# other imports

from pprint import pprint
from itertools import product


# other constants


# other functions


@time_it
def main(data: str) -> None:
    results = {0}
    stack = [0]

    microwave = Microwave(button_string=data)

    while stack:
        start_value = stack.pop()
        for button in microwave.buttons:
            new_value = button.do_calc(start_value)
            if new_value < 10_000 and new_value not in results:
                stack.append(new_value)
                results.add(new_value)

    print(f'All generated numbers: {', '.join(str(result) for result in sorted(results))}')
    print(f'End result: {sum(results)}')


if __name__ == "__main__":
    main(load_data(DATA_PATH))
    # main(test_data)

    # using test_data:
    #   End result: 35332647
    #   Finished 'main' in 30 milliseconds
    # using input data:
    #   End result: 38265882
    #   Finished 'main' in 30 milliseconds
