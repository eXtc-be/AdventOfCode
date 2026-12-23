# bfs.py -- a python implementation of the "Breadth First Search" path finding algorithm


# imports
from collections import deque
from itertools import permutations


# classes
class BFS:
    def __init__(self, nodes: dict[str, list[str]]):
        self._graph = dict()

        for node, connections in nodes.items():
            self.add_node(node, connections)

    def __str__(self) -> str:
        return '{\n' + '\n'.join(f'\t{k}: {v}' for k, v in sorted(self._graph.items())) + '\n}'

    def add_node(self, node: str, connections: list[str]):
        node_names = {name for name in self._graph.keys()}

        if node not in node_names:
            self._graph[node] = []
            node_names.add(node)

        for connection in connections:
            if connection not in node_names:
                self._graph[connection] = []
                node_names.add(node)

            self._graph[node].append(connection)
            self._graph[connection].append(node)

    def shortest_path(self, start: str, end: str) -> list[str] | None:
        parents = {start: None}
        queue = deque([start])

        while queue:
            current = queue.popleft()

            if current == end:
                path = []
                while current:
                    path.append(current)
                    current = parents[current]
                return path[::-1]

            for neighbor in self._graph[current]:
                if neighbor not in parents.keys():
                    parents[neighbor] = current
                    queue.append(neighbor)

        return None


# constants


# functions


if __name__ == '__main__':
    graph = BFS({
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['E', 'F'],
        'D': ['E', 'G'],
        'E': ['G'],
        'F': ['G'],
        'G': [],
    })

    print(graph)

    # shortest_path = graph.shortest_path('B', 'F')
    # print(f'the shortest path from B to F is ' + '->'.join(shortest_path))

    for start, end in permutations(graph._graph.keys(), 2):
        if shortest_path := graph.shortest_path(start, end):
            print(f'the shortest path between {start} and {end} is ' + '->'.join(shortest_path))
        else:
            print(f'there is no path between {start} and {end}')
