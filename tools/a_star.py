# a_star.py -- a python implementation of the A* path finding algorithm


# imports
from heapq import heapify, heappush, heappop
from itertools import combinations
from typing import Callable


# classes
class Node:
    def __init__(self, name: str, parent: Node | None = None):
        self.name = name
        self.parent = parent
        self.g = 0
        self.h = 0

    @property
    def f(self):
        return self.g + self.h

    def __str__(self) -> str:
        return f'Node({self.name}, {self.parent.name if self.parent else 'None'}, {self.f})'

    def __lt__(self, other):
        return self.f < other.f


class A_Star:
    def __init__(self, nodes: dict[str, dict[str, float]]):
        self._graph = dict()

        for node, connections in nodes.items():
            self.add_node(node, connections)

    def __str__(self) -> str:
        return '{\n' + '\n'.join(f'\t{k}: {v}' for k, v in sorted(self._graph.items())) + '\n}'

    def add_node(self, node: str, connections: dict[str, float]):
        node_names = {name for name in self._graph.keys()}

        if node not in node_names:
            self._graph[node] = {}
            node_names.add(node)

        for connection, weight in connections.items():
            if connection not in node_names:
                self._graph[connection] = {}
                node_names.add(node)

            self._graph[node][connection] = weight
            self._graph[connection][node] = weight

    def shortest_path(self, start: str, end: str, calc_h: Callable[[Node, Node], float]) -> list[str] | None:
        queue = []

        start_node = Node(start)
        end_node = Node(end)

        visited = set()

        heappush(queue, start_node)

        while queue:
            current = heappop(queue)

            if current.name == end:
                path = []
                while current:
                    path.append(current.name)
                    current = current.parent
                return path[::-1]

            for neighbor, weight in self._graph[current.name].items():
                if neighbor not in visited:
                    neighbor_node = Node(neighbor, current)
                    # for graphs where nodes are placed on a grid,
                    # weight should be replaced with 1.0
                    neighbor_node.g = current.g + weight
                    neighbor_node.h = calc_h(current, neighbor_node)
                    heappush(queue, neighbor_node)

            visited.add(current.name)

        return None


# constants


# functions
def my_calc_h(node_1: Node, node_2: Node) -> float:
    # for graphs where nodes are placed on a grid,
    # this should return the Manhattan distance between current and neighbor
    return 0.0


if __name__ == '__main__':
    graph = A_Star({
        'A': {'B': 3.0, 'C': 3.0},
        'B': {'D': 3.5, 'E': 2.8},
        'C': {'E': 2.8, 'F': 3.5},
        'D': {'E': 3.1, 'G': 10.0},
        'E': {'G': 7.0},
        'F': {'G': 2.5},
        'G': {},
    })

    print(graph)

    print()

    # if shortest_path := graph.shortest_path('B', 'F', my_calc_h):
    #     print(f'the shortest path from B to F is ' + '->'.join(shortest_path))
    # else:
    #     print(f'there is no path between B and F')
    #
    for start, end in combinations(graph._graph.keys(), 2):
        if shortest_path := graph.shortest_path(start, end, my_calc_h):
            print(f'the shortest path between {start} and {end} is ' + '->'.join(shortest_path))
        else:
            print(f'there is no path between {start} and {end}')
