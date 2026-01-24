# aoc_2025_11_A_1.py - Day 11: Reactor - part 1
# How many different paths lead from you to out?
# https://adventofcode.com/2025/day/11
# DFS counting all paths


from tools import time_it

# other imports

from pprint import pprint
from dataclasses import dataclass, field


DATA_PATH = './input_2025_11'

# other constants
START = 'you'
END = 'out'


# classes
@dataclass
class Device:
    name: str
    connections: list[str] = field(default_factory=list)

    def __hash__(self):
        return hash(self.name)


def load_data(path: str) -> list[str]:
    with open(path) as f:
        return f.read().splitlines()


# other functions
def create_devices(lines: list[str]) -> list[Device]:
    return [
        Device(line.split(':')[0], [connection for connection in line.split(':')[1].split()])
        for line in lines
    ]


def get_paths(devices: list[Device], start: Device) -> int:
    paths = 0

    stack = [start.name]

    while stack:
        node = stack.pop()
        if node == END:
            paths += 1
        else:
            stack.extend([device for device in devices if device.name == node][0].connections)

    return paths


test_data = '''
aaa: you hhh
you: bbb ccc
bbb: ddd eee
ccc: ddd eee fff
ddd: ggg
eee: out
fff: out
ggg: out
hhh: ccc fff iii
iii: out
'''.strip().splitlines()


@time_it
def main(data_lines: list[str]) -> None:
    devices = create_devices(data_lines)
    start = [device for device in devices if device.name == START][0]

    result = get_paths(devices, start)

    print(f'End result: {result}')


if __name__ == "__main__":
    main(load_data(DATA_PATH))
    # main(test_data)

    # using test_data:
    #   End result: 5
    #   Finished 'main' in less than a millisecond
    # using input data:
    #   End result: 634
    #   Finished 'main' in 24 milliseconds
