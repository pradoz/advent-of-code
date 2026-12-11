from pathlib import Path
from collections import deque


'''
2x2=not enough neighbors to be center

3x3=4 neighbors
4--9--2
|  |  |
1--6--5
|  |  |
3--8--7

4x4= no center
5x5=8 neighbors
4--9--2--2--2
|  |  |  |  |
1--6--5--5--5
|  |  |  |  |
3--8--7--7--7
|  |  |  |  |
3--8--7--7--7
|  |  |  |  |
3--8--7--7--7

degree(internal)=4
degree(side)=3
degree(corner)=2
'''


def read(lines: list[str]) -> dict[int, set[int]]:
    graph = dict()
    for line in lines:
        line = line.strip()
        parts = line.split("-")
        u = int(parts[0])
        parts_to = parts[1].split(",")
        vs = {int(v) for v in parts_to}
        if u not in graph:
            graph[u] = set(vs)
        else:
            for v in vs:
                graph[u].add(int(v))

        for v in vs:
            if v not in graph:
                graph[v] = set()
            graph[v].add(u)
    return graph


def part1(graph: dict[int, set[int]]) -> int:
    interiors = set()
    exteriors = set()
    for u, v in graph.items():
        if len(v) == 4:
            interiors.add(u)
        if len(v) == 3 or len(v) == 2:
            exteriors.add(u)

    distances = dict()
    for start in interiors:
        queue = deque([(start, 0)])
        visited = {start}
        while queue:
            curr, dist = queue.popleft()
            if curr in exteriors:
                distances[start] = dist
                break
            for node in graph[curr]:
                if node not in visited:
                    visited.add(node)
                    queue.append((node, dist + 1))
    node = None
    result = -1
    for key, val in distances.items():
        if val > result:
            node = key
            result = val
    return node


def distances_from(graph: dict[int, set[int]], start: int) -> dict[int, int]:
    distances = dict()
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        curr, dist = queue.popleft()
        distances[curr] = dist
        for node in graph[curr]:
            if node not in visited:
                visited.add(node)
                queue.append((node, dist + 1))
    return distances


def rotate_positions(positions):
    rotated = {}
    for node, (x, y) in positions.items():
        rotated[node] = (-y, x)
    return rotated


def flip_positions(positions):
    flipped = {}
    for node, (x, y) in positions.items():
        flipped[node] = (-x, y)
    return flipped


def part2(
    graph: dict[int, set[int]],
    target: int,
    anchors: dict[int, tuple[int, int]],
) -> int:
    corners = set()
    for u, v in graph.items():
        if len(v) == 2:
            corners.add(u)

    corner_distances = dict()
    for start in corners:
        distances = distances_from(graph, start)
        corner_distances[start] = distances

    a = min(corners)
    from_a = corner_distances[a]

    b = None
    side_steps = float('inf')
    for c in corners:
        if c == a:
            continue
        dist = from_a[c]
        if dist < side_steps:
            b = c
            side_steps = dist

    from_b = corner_distances[b]

    positions = dict()
    for node in graph:
        dist_a = from_a[node]
        dist_b = from_b[node]
        x = (dist_a - dist_b + side_steps) // 2
        y = dist_a - x
        positions[node] = (x, y)

    needed = set(anchors).union({target})
    curr = {node: positions[node] for node in needed}

    for _ in range(4):
        for candidate in (curr, flip_positions(curr)):
            dx = anchors[1][0] - candidate[1][0]
            dy = anchors[1][1] - candidate[1][1]

            if all(
                (candidate[node][0] + dx, candidate[node][1] + dy) == point
                for node, point in anchors.items()
            ):
                x, y = candidate[target]
                return (x + dx, y + dy)
        curr = rotate_positions(curr)

    return -1


if __name__ == "__main__":
    fname = "sample.txt"
    fname = "input.txt"  # gitignored
    with (Path(__file__).resolve().parents[1] / fname).open() as source:
        data = read(source.readlines())

    part1_result = part1(data)

    if fname == "sample.txt":
        target = 7
        anchors = {
            1: (11, 20),
            2: (10, 22),
            3: (12, 20),
        }
    else:
        target = 2026
        anchors = {
            1: (47, 30),
            2: (29, 59),
            3: (56, 35),
        }
    part2_result = part2(data, target, anchors)

    part1_expected = 6
    part2_expected = -1
    if fname == "sample.txt":
        assert part1_result == part1_expected, f"Got: {part1_result}. Expected: {part1_expected}"
        assert part2_result == part2_expected, f"Got: {part2_result}. Expected: {part2_expected}"

    print(f"Part 1: {part1_result}")
    print(f"Part 2: {part2_result}")
