# aoc_2026_06_A_1.py - Day 6: Obscured Airfield - part 1
# Analyze the wire connections described in the instruction manual. What is
# the ID of the light which is exactly in the middle of the grid?
# https://adventofcode.com/2026/day/6


from tools import time_it

# other imports

from pprint import pprint
from collections import defaultdict


DATA_PATH = './input_2026_06'

# other constants


# classes


def load_data(path: str) -> list[str]:
    with open(path) as f:
        return f.read().splitlines()


# other functions
def construct_graph(data_lines: list[str]) -> defaultdict:
    graph = defaultdict(list)

    # construct graph
    for line in data_lines:
        first, rest = line.split('-')
        start = int(first)
        others = [int(other) for other in rest.split(',')]

        graph[start] += others

        for other in others:
            graph[other].append(start)

    return graph


def find_graph_middle(graph: defaultdict) -> int:
    # copy the graph
    my_graph = defaultdict(list)
    for k, v in graph.items():
        my_graph[k] = v[:]

    while len(my_graph) > 1:
        to_remove = [node for node in my_graph if len(my_graph[node]) <= 2]
        for node in to_remove:
            # remove node from all neighbor lists
            for neighbor in my_graph[node]:
                my_graph[neighbor].remove(node)
            # remove node from my_graph
            del my_graph[node]

    return list(my_graph.keys())[0]


test_data = '''
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
'''.strip().splitlines()


@time_it
def main(data_lines: list[str]) -> None:
    result = 0

    graph = construct_graph(data_lines)

    print(f'End result: {find_graph_middle(graph)}')


if __name__ == "__main__":
    main(load_data(DATA_PATH))
    # main(test_data)

    # using test_data:
    #   End result: 6
    #   Finished 'main' in less than a millisecond
    # using input data:
    #   End result: 1594
    #   Finished 'main' in 6 milliseconds
