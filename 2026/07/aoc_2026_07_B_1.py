# aoc_2026_07_B_1.py - Day 7: Lava Flows - part 2
# Check your location instructions again. What are the coordinates of the X?
# https://adventofcode.com/2026/day/7

# it appears there is at least one loop in the path to/from X
# the only solution to solve one of those is to treat it as a system of equations
# and solve with a library like z3. not going to do that...


from aoc_2026_07_A_1 import (
    DATA_PATH,
    load_data,
    test_data, get_locations, RelativeLocation,
)

from tools import time_it

# other imports

from pprint import pprint


# other constants


# other functions


@time_it
def main(data_lines: list[str]) -> None:
    locations = get_locations(data_lines)

    # replace all relative/between strings with an actual location instance (if possible)
    for location in locations:
        location.set_relatives(locations)

    # get all locations with an unknown relative (i.e. not found in previous step)
    # and create new locations relative to them
    for location in [
        loc for loc in locations
        if loc.__class__.__name__ == 'RelativeLocation' and isinstance(loc.relative_to, str)
    ]:
        new_location = RelativeLocation(
            name=location.relative_to,
            location=None,
            relative_to=location.name,
            relative_location=-location.relative_location,
        )
        locations.append(new_location)

    # replace all newly created relative strings with an actual location instance
    for location in locations:
        location.set_relatives(locations)

    X = [location for location in locations if location.name == 'X'][0]

    while X.location is None:
        for location in locations:
            if location.location is None:
                location.calc_location()

    print(f'End result: {X.location.x},{X.location.y}')


if __name__ == "__main__":
    main(load_data(DATA_PATH))
    # main(test_data)

    # no 'X' in test_data:
    #   End result: xxx
    #   Finished 'main' in xxx
    # using input data:
    #   End result: xxx
    #   Finished 'main' in xxx
