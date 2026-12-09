# aoc_2026_08_A_1.py - Day 08: Word Pass - part 1
# Using the seed, password start, and password length given to you by the Elves, what is the password?
# https://adventofcode.com/2026/day/8


from tools import time_it

# other imports

from pprint import pprint


DATA_PATH = './input_2026_08'

# other constants


# classes


def load_data(path: str) -> list[str]:
    with open(path) as f:
        return f.read().splitlines()


# other functions

def get_parameters(data_lines: list[str]) -> tuple[str, int, int]:
    seed = ''
    pw_start = pw_length = 0

    for line in data_lines:
        if 'Seed' in line:
            seed = line.split()[-1]
        elif 'start' in line:
            pw_start = int(line.split()[-1])
        elif 'length' in line:
            pw_length = int(line.split()[-1])
        else:
            raise ValueError(f'unknown parameter "{line.split(':')[0]}"')

    return seed, pw_start, pw_length


test_data = '''
Seed: abcde
Password start: 60
Password length: 8
'''.strip().splitlines()


@time_it
def main(data_lines: list[str]) -> None:
    seed, pw_start, pw_length = get_parameters(data_lines)
    print(seed, pw_start, pw_length)

    password = seed
    count = 1

    while len(password) < pw_start + pw_length:
        password += password[count-1:count-1+count][::-1]
        print(password)
        count += 1

    result = password[pw_start-1:pw_start-1+pw_length]

    print(f'End result: {result}')


if __name__ == "__main__":
    # main(load_data(DATA_PATH))
    main(test_data)

    # using test_data:
    #   End result: dceacbed
    #   Finished 'main' in less than a millisecond
    # using input data:
    #   End result: dthdmkthbqmktvth
    #   Finished 'main' in less than a millisecond
