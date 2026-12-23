# dfs.py -- a python implementation of the "Depth First Search" path finding algorithm


# imports


# classes
class DFS:
    def __init__(self, nodes: dict[str, list[str]]):
        self._graph = dict()

        for node, connections in nodes.items():
            self.add_node(node, connections)

    def __str__(self) -> str:
        return '{\n' + '\n'.join(f'\t{k}: {v}' for k, v in sorted(self._graph.items())) + '\n}'

    def add_node(self, node: str, connections: list[str]):
        node_names = {name for name in self._graph.keys()}

        if node not in node_names:
            self._graph[node] = set()
            node_names.add(node)

        for connection in connections:
            if connection not in node_names:
                self._graph[connection] = set()
                node_names.add(node)

            self._graph[node].add(connection)
            self._graph[connection].add(node)

    def shortest_path(self, start: str) -> list[str]:
        visited, stack = [], [start]

        while stack:
            current = stack.pop()

            if current not in visited:
                stack.extend(reversed(self._graph[current]))

                visited.append(current)

        return visited


# constants


# functions


if __name__ == '__main__':
    graph = DFS({
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['E', 'F'],
        'D': ['E', 'G'],
        'E': ['G'],
        'F': ['G'],
        'G': [],
    })

    print(graph)

    # shortest_path = graph.shortest_path('B')
    # print(f'the shortest path from {'B'} is ' + '->'.join(shortest_path))
    #
    for start in graph._graph.keys():
        shortest_path = graph.shortest_path(start)
        print(f'the shortest path from {start} is ' + '->'.join(shortest_path))
