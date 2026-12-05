# aoc_2026_05_B_1.py - Day 5: Rhythmic Factory - part 2
# What is the sum of every number reachable in any number of button presses?
# https://adventofcode.com/2026/day/5

# takes way too long and the result is not correct for the actual input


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
    results = set()
    counter = 0
    stop_counter = 0

    microwave = Microwave(button_string='[nop] ' + data)

    for combo in product(microwave.buttons, repeat=10):
        numbers = len(results)

        for button in combo:
            counter += 1
            if counter % 1_000_000 == 0:
                print(f'{counter:,}')

            result = button.do_calc(microwave.display)
            if len(str(result)) <= 4:
                microwave.display = button.do_calc(microwave.display)

            results.add(microwave.display)

        if len(results) == numbers:
            stop_counter += 1
            if stop_counter > 50_000_000:
                break

    print(f'All generated numbers: {', '.join(str(result) for result in sorted(results))}')
    print(f'End result: {sum(results)}')


if __name__ == "__main__":
    main(load_data(DATA_PATH))
    # main(test_data)

    # using test_data without stop_counter and repeat=9:
    #   End result: 35332647
    #   Finished 'main' in 4 minutes and 40 seconds
    # using test_data with stop_counter=35_000_000 and repeat=9:
    #   End result: 35332647
    #   Finished 'main' in 4 minutes and 4 seconds
    # using test_data with stop_counter=30_000_000 and repeat=9:
    #   End result: 35332647
    #   Finished 'main' in 3 minutes and 24 seconds
    # using input data with stop_counter=30_000_000 and repeat=9 (270,000,000 button presses):
    #   End result: 38252948 -- too low
    #   Finished 'main' in 3 minutes and 25 seconds
    # using input data with stop_counter=30_000_000 and repeat=10 (300,000,000 button presses):
    #   End result: 38252948 -- too low
    #   Finished 'main' in 3 minutes and 56 seconds
    # using input data with stop_counter=50_000_000 and repeat=10 (500,000,000 button presses):
    #   End result: 38252948 -- too low
    #   Finished 'main' in 5 minutes and 58 seconds
    # using input data:
    #   End result: xxx
    #   Finished 'main' in xxx
