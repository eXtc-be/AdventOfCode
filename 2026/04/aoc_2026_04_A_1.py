# aoc_2026_04_A_1.py - Day 4: Perilous Pier - part 1
# Figure out the fewest number of instructions required to reprint each
# barcode in the list. What is the total number of required instructions?
# https://adventofcode.com/2026/day/4


from tools import time_it

# other imports

from pprint import pprint
from itertools import product
from functools import cache


DATA_PATH = './input_2026_04'

# other constants
ELEMENTS = 'roygbv'


# classes


def load_data(path: str) -> list[str]:
    with open(path) as f:
        return f.read().splitlines()


# other functions
def check_sequence(target: str, sequence: str) -> bool:
    repeat = len(target) // len(sequence) + 1
    return all(t == s for t, s in zip(target, (sequence * repeat)[:len(target)]) if t != '?')


@cache
def check_sequences(target: str, candidate) -> int:
    # check every sequence string length
    for i in range(1, len(candidate)):
        if check_sequence(target, candidate[:i]):
            return i

    return 0


def replace_wildcards(string: str, replace: tuple[str, ...]) -> str:
    result = string[:]

    for char in replace:
        result = result.replace('?', char, 1)

    return result


def find_shortest_sequence(target: str) -> int:
    # if the target consist of only '?', or if the target consist of a single color plus one or more '?'
    # the only possible answer is 1
    if target.count('?') >= len(target) - 1:
        return 1

    # if the target consist of '?' and only one color, the answer is 1
    if len(set(target)) == 2 and '?' in target:
        return 1

    results = []

    if c := target.count('?'):
        # if target contains any wildcards, generate all combinations
        for i, combination in enumerate(product([''] + [el for el in ELEMENTS], repeat=c)):
            if i % 100000 == 0:
                print(f'\t\ttrying combo "{''.join(combination)}"')
            if seq_len := check_sequences(target, replace_wildcards(target, combination)):
                results.append(seq_len)
                # return seq_len
        return min(results) if results else 0
    else:
        # no wildcards
        return check_sequences(target, target)

    return 0


test_data = '''
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
'''.strip().splitlines()


@time_it
def main(data_lines: list[str]) -> None:
    result = 0
    max_len = len(f'{len(data_lines)}')

    for i, line in enumerate(data_lines):
        print(f'{i:{f'{max_len}d'}}/{len(data_lines)}: {line}')
        sub_result = find_shortest_sequence(line)
        print(f' -> {sub_result}')
        result += sub_result

    print(f'End result: {result}')


if __name__ == "__main__":
    main(load_data(DATA_PATH))
    # main(test_data)

    # using test_data:
    #   End result: 16
    #   Finished 'main' in 2.3 seconds
    # using input data:
    #   End result: 7139 -- too low
    #   Finished 'main' in 12 minutes and 49 seconds
    # using input data with caching:
    #   End result: 7139
    #   Finished 'main' in 7 minutes and 5 seconds
    # using input data with caching and shortcut for special case 1:
    #   End result: 7139
    #   Finished 'main' in 1 minute and 26 seconds
    # using input data with caching and shortcut for special cases 1, 2:
    #   End result: 7139
    #   Finished 'main' in 1 minute and 12 seconds
    # using input data:
    #   End result: xxx
    #   Finished 'main' in xxx
