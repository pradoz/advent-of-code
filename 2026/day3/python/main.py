from pathlib import Path
from dataclasses import dataclass
from itertools import combinations


def read(lines: list[str]) -> list[list[str]]:
    N = len(lines)  # assume a square grid
    grid = [[0 for _ in range(N)] for _ in range(N)]
    for i in range(N):
        for j in range(N):
            grid[i][j] = lines[i][j]
    return grid


def in_bounds(x: int, y: int, N: int) -> bool:
    return 0 <= x < N and 0 <= y < N


# does work for rotated version
# def find_square_from_upper_left(grid: list[list[str]], ul: tuple[int], offset: int) -> int:
#     N = len(grid)
#
#     directions = (
#         (0, 0),
#         (0, offset),
#         (offset, 0),
#         (offset, offset),
#     )
#
#     x, y = ul
#     for d in directions:
#         dx = x + d[0]
#         dy = y + d[1]
#         if not in_bounds(dx, dy, N) or not grid[dx][dy] == "#":
#             return 0
#     return 1


def to_trees(grid: list[list[str]]) -> set[tuple[int, int]]:
    trees = set()
    for i, row in enumerate(grid):
        for j, cell in enumerate(row):
            if cell == "#":
                trees.add((i, j))
    return trees


def find_square(trees: set[tuple[int, int]], a: tuple[int, int], b: tuple[int, int]) -> bool:
    ab = (b[0] - a[0], b[1] - a[1])
    ab_rot = (ab[1], -1*ab[0])
    c = (a[0] + ab_rot[0], a[1] + ab_rot[1])
    d = (b[0] + ab_rot[0], b[1] + ab_rot[1])
    return all(t in trees for t in (a, b, c, d))


def part1(grid: list[list[str]]) -> int:
    N = len(grid)
    count = 0
    trees = to_trees(grid)

    for i in range(N):
        for j in range(N):
            for offset in range(1, N+1):
                count += find_square(trees, (i, j), (i, j + offset))

    return count


def part2(grid: list[list[str]]) -> int:
    count = 0
    trees = to_trees(grid)

    for a, b in combinations(sorted(trees), 2):
        if b[1] - a[1] <= 0:
            continue
        count += find_square(trees, a, b)

    return count


if __name__ == "__main__":
    fname = "sample.txt"
    fname = "input.txt"  # gitignored
    with (Path(__file__).resolve().parents[1] / fname).open() as source:
        data = read(source.readlines())

    part1_result = part1(data)
    part2_result = part2(data)

    # part1_expected = 1  # 4 largest corners
    # part1_expected = 30  #  full
    part1_expected = 1  # rotated
    part2_expected = 5
    # part1_expected = 196  #  full
    if fname == "sample.txt":
        assert part1_result == part1_expected, f"Got: {part1_result}. Expected: {part1_expected}"
        assert part2_result == part2_expected, f"Got: {part2_result}. Expected: {part2_expected}"

    print(f"Part 1: {part1_result}")
    print(f"Part 2: {part2_result}")
