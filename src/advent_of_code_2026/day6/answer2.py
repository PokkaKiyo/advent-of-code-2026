import math
import sys
from collections import defaultdict

import numpy as np

from advent_of_code_2026.utils import get_input

type AdjacencyGraph = dict[int, list[int]]
type Depth = int
type DepthMapping = dict[int, Depth]
type Grid = np.ndarray[tuple[int, int]]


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


def categorize_nodes(graph: AdjacencyGraph) -> tuple[set[int], set[int], set[int]]:
    sizes = defaultdict(list)
    for key, val in graph.items():
        sizes[len(val)].append(key)

    corner = set()
    side = set()
    inner = set()
    for size, val in sizes.items():
        assert 2 <= size <= 4
        if size == 2:
            corner.update(val)
        elif size == 3:
            side.update(val)
        else:
            inner.update(val)
    return corner, side, inner


def generate_depth_mapping(
    *,
    graph: AdjacencyGraph,
    outer: set[int],
    inner: set[int],
) -> DepthMapping:
    depth = 0
    depth_mapping: DepthMapping = {o: 0 for o in outer}
    seen: set[int] = set()
    while inner:
        seen.update(outer)
        outer, outer_ = set(), outer
        for key in outer_:
            adjacent = graph[key]
            for x in adjacent:
                if x not in seen:
                    outer.add(x)
        inner.difference_update(outer)

        depth += 1
        depth_mapping.update({o: depth for o in outer})
    return depth_mapping


def fill_row(row: int, grid: Grid, seen: set[int], graph: AdjacencyGraph):
    for adjacent in graph[grid[row - 1][0]]:
        if adjacent not in seen:
            grid[row][0] = adjacent
            seen.add(adjacent)
            break

    for col in range(1, len(grid)):
        left = grid[row][col - 1]
        top = grid[row - 1][col]
        common = set(graph[left]).intersection(graph[top]).difference(seen)
        assert len(common) == 1
        grid[row][col] = common.pop()
        seen.add(grid[row][col])


def find_positions(grid: Grid):
    coords = {t: tuple(map(int, np.argwhere(grid == t)[0])) for t in (1, 2, 3, 2026)}
    r1, c1 = coords[1]
    r2, c2 = coords[2]
    r3, c3 = coords[3]

    expected_dist_1_2 = 47 - 29, 30 - 59  # (18, -29)
    expected_dist_1_3 = 47 - 56, 30 - 35  # (-9, -5)
    expected_dist_2_3 = 29 - 56, 59 - 35  # (-27, 24)

    actual_1_2 = r1 - r2, c1 - c2
    actual_1_3 = r1 - r3, c1 - c3
    actual_2_3 = r2 - r3, c2 - c3
    # print(f"{actual_1_2}, {actual_1_3}, {actual_2_3}")

    if (
        actual_1_2 == expected_dist_1_2
        and actual_1_3 == expected_dist_1_3
        and actual_2_3 == expected_dist_2_3
    ):
        base_coords = coords[2026]
        answer = (base_coords[0] + (47 - r1), base_coords[1] + (30 - c1))  # (30, 53)
        return answer
    return None


def main() -> int:
    data = get_input(__file__)
    graph = organize_nodes(data)
    grid_length = int(math.sqrt(len(graph)))
    grid = np.zeros((grid_length, grid_length), dtype=int)
    corners, *_ = categorize_nodes(graph)

    # create the first row
    grid[0][0] = min(corners)
    row = 0
    seen = {grid[0][0]}
    for col in range(1, grid_length):
        prev = grid[row][col - 1]
        for adjacent in graph[prev]:
            if adjacent not in seen and len(graph[adjacent]) < 4:
                seen.add(adjacent)
                grid[row][col] = adjacent
                break

    for row in range(1, grid_length):
        fill_row(row=row, grid=grid, seen=seen, graph=graph)
    # print(f"{corners=}")
    # pprint(grid.tolist(), width=1000)

    variations = [np.rot90(grid, k) for k in range(4)]
    variations.extend([np.rot90(np.fliplr(grid), k) for k in range(4)])
    for variation in variations:
        if answer := find_positions(variation):
            print(answer)
            break

    return 0


if __name__ == "__main__":
    sys.exit(main())
