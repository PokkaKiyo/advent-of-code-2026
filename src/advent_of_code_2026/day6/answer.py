import sys
from collections import defaultdict

from advent_of_code_2026.utils import get_input

type AdjacencyGraph = dict[int, list[int]]


def organize_nodes(data: str) -> AdjacencyGraph:
    nodes: AdjacencyGraph = defaultdict(list)
    for line in data.splitlines():
        node, _, neighbours = line.partition("-")
        node_ = int(node)
        for neighbour in neighbours.split(","):
            neighbour_ = int(neighbour)
            nodes[node_].append(neighbour_)
            nodes[neighbour_].append(node_)
    return nodes


def categorize_nodes(graph: AdjacencyGraph) -> tuple[set[int], set[int]]:
    sizes = defaultdict(list)
    for key, val in graph.items():
        sizes[len(val)].append(key)
    inner, outer = [], []
    for size, val in sizes.items():
        assert 2 <= size <= 4
        if size == 4:
            inner.extend(val)
        else:
            outer.extend(val)
    return set(outer), set(inner)


def main() -> int:
    data = get_input(__file__)
    graph = organize_nodes(data)
    outer, inner = categorize_nodes(graph)
    assert len(outer) < len(inner)

    seen: set[int] = set()
    while len(inner) > 1:
        seen.update(outer)
        outer, outer_ = set(), outer
        for key in outer_:
            adjacent = graph[key]
            for x in adjacent:
                if x not in seen:
                    outer.add(x)
        inner.difference_update(outer)

    assert len(inner) == 1
    print(inner.pop())  # 887

    return 0


if __name__ == "__main__":
    sys.exit(main())
