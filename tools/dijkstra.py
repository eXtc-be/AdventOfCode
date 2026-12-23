# dijkstra.py -- a python implementation of the Dijkstra path finding algorithm


# imports
from heapq import heappop, heappush
from itertools import combinations


# classes
class Dijkstra:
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

    def _shortest_distances(self, source: str):
        distances = {node: float('inf') for node in self._graph}
        distances[source] = 0.0

        queue = []
        heappush(queue, (0, source))

        visited = set()

        while queue:
            current_distance, current_node = heappop(queue)
            if current_node in visited:
                continue  # node already visited, skip to the next one

            for neighbor, weight in self._graph[current_node].items():
                tentative_distance = current_distance + weight
                if tentative_distance < distances[neighbor]:
                    distances[neighbor] = tentative_distance
                    heappush(queue, (tentative_distance, neighbor))

            visited.add(current_node)

        predecessors = {node: None for node in self._graph}

        for node, distance in distances.items():
            for neighbor, weight in self._graph[node].items():
                if distances[neighbor] == distance + weight:
                    predecessors[neighbor] = node

        return distances, predecessors

    def shortest_path(self, source: str, target: str) -> list[str]:
        _, predecessors = self._shortest_distances(source)

        path = []
        current_node = target

        while current_node:
            path.append(current_node)
            current_node = predecessors[current_node]

        path.reverse()

        return path


# constants


# functions


if __name__ == '__main__':
    graph = Dijkstra({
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

    # if shortest_path := graph.shortest_path('B', 'F'):
    #     print(f'the shortest path from B to F is ' + '->'.join(shortest_path))
    # else:
    #     print(f'there is no path between B and F')

    for start, end in combinations(graph._graph.keys(), 2):
        if shortest_path := graph.shortest_path(start, end):
            print(f'the shortest path between {start} and {end} is ' + '->'.join(shortest_path))
        else:
            print(f'there is no path between {start} and {end}')
