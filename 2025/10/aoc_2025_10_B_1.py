# aoc_2025_10_B_1.py - Day 10: Factory - part 2
# Analyze each machine's joltage requirements and button wiring schematics.
# What is the fewest button presses required to correctly configure the
# joltage level counters on all the machines?
# https://adventofcode.com/2025/day/10

# using Dijkstra's algorithm to explore all possible combinations of valid button presses
# starting with the one that has the lowest difference with the target
# using this strategy does not find a solution for every input

from aoc_2025_10_A_1 import (
    DATA_PATH,
    load_data,
    test_data,
    create_machines,
    Mode,
    Button,
)

from tools import time_it

# other imports
from pprint import pprint
from sys import maxsize
from dataclasses import dataclass


# other constants
VERBOSE = 10_000


@dataclass
class Combo:
    state_j: tuple[int, ...]
    state_t: tuple[int, ...]
    button: Button
    distance: int = maxsize
    processed: bool = False
    complete: bool = False


# other functions
def find_combo_joltages(targets: list[int], joltages: list[int], buttons: list[Button]) -> int | None:
    def get_neighbors(buttons: list[Button], idx: int, targets: tuple[int, ...]) -> list[Button]:
        return [
            button
            for button in buttons
            if idx in button.wiring and all(targets[i] != 0 for i in button.wiring)
        ]

    def calc_state_j(joltages: tuple[int, ...], button: Button, diff: int) -> tuple[int, ...]:
        state = [j for j in joltages]  # make a copy
        for i in button.wiring:
            state[i] += diff
        return tuple(state)

    def get_next_smaller(state_j: tuple[int, ...], state_t: tuple[int, ...]) -> tuple[int, int]:
        # start with the largest diff
        smallest_diff = maxsize
        # smallest_diff = max(target - value for target, value in zip(targets, state))
        smallest_idx = -1
        for i, (target, value) in enumerate(zip(state_t, state_j)):
            if target > 0 and target - value <= smallest_diff:
                smallest_diff = target - value
                smallest_idx = i

        return smallest_diff, smallest_idx

    def get_next_combo(combos: list[Combo]) -> Combo | None:
        result = combos[0]
        for combo in combos[1:]:
            if combo.distance < result.distance:
                result = combo
        return result

    # list of Combo instances to keep track of each combination's
    # distance to the start node, processed state and completeness
    combos = [Combo(
        tuple(joltages), tuple(targets), Button(),
        distance=0
    )]

    while not all(combo.processed for combo in combos):
        current_combo = get_next_combo([combo for combo in combos if not combo.processed])

        smallest_diff, smallest_idx = get_next_smaller(current_combo.state_j, current_combo.state_t)

        if smallest_idx < 0:  # didn't find any buttons to advance the current state -- mark current state and continue
            current_combo.processed = True
            current_combo.distance = maxsize  # necessary?
            continue

        for v in get_neighbors(buttons, smallest_idx, current_combo.state_t):
            # create new combo instance and add it to the list
            new_state_j = calc_state_j(current_combo.state_j, v, smallest_diff)
            new_state_t = [
                0 if new_state_j[i] == targets[i] else current_combo.state_t[i]
                for i in range(len(current_combo.state_t))
            ]
            # mark complete or not depending on whether all joltages are equal to their target
            complete = True if all(new_state_j[i] == targets[i] for i in range(len(targets))) else False
            combos.append(Combo(
                new_state_j, tuple(new_state_t), v,
                distance=current_combo.distance + smallest_diff,
                complete=complete,
                processed=True if complete else False,
            ))

        # mark this candidate as processed
        current_combo.processed = True

    completed = [combo for combo in combos if combo.complete]

    return min(combo.distance for combo in completed) if completed else None


@time_it
def main(data_lines: list[str]) -> None:
    machines = create_machines(data_lines)

    result = 0

    for machine in machines:
        # print(f'machine {machines.index(machine)}')
        r = find_combo_joltages(machine.target_j, machine.joltages, machine.buttons)
        # print(f'{result} + {r} = {result + r}')
        result += r if r else 0
        # print('-' * 100)

    print(f'End result: {result}')


if __name__ == "__main__":
    main(load_data(DATA_PATH))
    # main(test_data)

    # using test_data:
    #   End result: 33
    #   Finished 'main' in less than a millisecond
    # using input data:
    #   End result: 3241 -- too low -- some input lines do not have a solution with the current algorithm
    #   Finished 'main' in 52 milliseconds
