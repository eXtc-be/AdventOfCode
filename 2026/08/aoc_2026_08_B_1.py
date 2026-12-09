# aoc_2026_08_B_1.py - Day 08: Word Pass - part 2
# Add 100000000000000 to your password start. What is the new password?
# https://adventofcode.com/2026/day/8
import math
from random import seed
from sys import set_int_max_str_digits

from aoc_2026_08_A_1 import (
    DATA_PATH,
    load_data,
    test_data,
    get_parameters,
)

from tools import time_it

# other imports

from pprint import pprint


# other constants


# other functions
def calc_row(tn: int) -> int:
    return int(math.sqrt(1/4 + 2 * tn) - 1/2)


def calc_tn(row: int) -> int:
    return row * (row + 1) // 2


def find_letter(pos: int, seed: str) -> str:
    # string = generate_string(seed, pos + 1)

    # print(f'{pos + 1} -> {string[pos]}')
    # print(string[:pos] + '[' + string[pos] + ']' + string[pos + 1:])

    if pos < len(seed):
        return seed[pos]

    row = calc_row(pos - len(seed)) + 1
    before = calc_tn(row - 1) + len(seed)
    row_index = pos - before

    # print(string[:before] + '[' + string[before:before + row] + ']' + string[before + row:])

    # print(
    #     ' ' * before
    #     + string[before:before + row_index]
    #     + '[' + string[before:before + row][row_index] + ']'
    #     + string[before + row_index + 1:before + row]
    # )

    # origin = string[row - 1:row + row - 1]
    # print(string[:row - 1] + '[' + origin + ']' + string[row + row - 1:])
    # print(' ' * (row - 1) + origin[:row - row_index - 1] + '[' + origin[row - row_index - 1] + ']' + origin[row - row_index:])

    # print('-' * 80)

    return find_letter(row - 1 + row - row_index - 1, seed)


def generate_string(seed: str, length: int) -> str:
    string = seed
    count = 1

    while len(string) < length:
        # print(f'Step {count}:')
        # print(f'{string}')
        # print(f'{' ' * (count-1)}{'^' * count}{' ' * (len(string) - 2 * count + 1)}{'v' * count}')

        string += string[count-1:count-1+count][::-1]

        # print(f'{string}')
        # print()

        count += 1

    return string


@time_it
def main(data_lines: list[str]) -> None:
    seed, pw_start, pw_length = get_parameters(data_lines)
    pw_start += 100000000000000
    print(seed, pw_start, pw_length)
    # print('=' * 80)

    # string = generate_string(seed, pw_start + pw_length)
    # exit()

    password = ''
    for i in range(pw_length):
        password += find_letter(pw_start + i - 1, seed)
        # print('=' * 80)

    print(f'End result: {password}')


if __name__ == "__main__":
    main(load_data(DATA_PATH))
    # main(test_data)

    # # test calc_row function
    # for tn in [int(el) for el in '1 3 6 10 15 21 28 36 45 55'.split()]:
    #     print(f'{tn:2d} -> {calc_row(tn):2d}')

    # using test_data:
    #   End result: edebcaac
    #   Finished 'main' in less than a millisecond
    # using input data:
    #   End result: qtktvdbqmkhtvdbq
    #   Finished 'main' in less than a millisecond
