from pathlib import Path


UP = (-1, 0)
DOWN = (1, 0)
LEFT = (0, -1)
RIGHT = (0, 1)

CONNECTIONS = {
    "#": set(),
    # (dr, dc)
    "|": {UP, DOWN},
    "-": {LEFT, RIGHT},
    "F": {DOWN, RIGHT},
    "7": {DOWN, LEFT},
    "L": {UP, RIGHT},
    "J": {UP, LEFT},
}

PRINT_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def read(lines: list[str]) -> list[str]:
    return [line.rstrip() for line in lines]


def select_candidates(curr: str) -> set[str]:
    if curr in CONNECTIONS.keys():
        return {curr}
    if curr == ".":
        return set(CONNECTIONS) - {"#"}
    raise ValueError(f"ERROR selecting candidates for: {curr}")


def is_compatible(shape: str, neighbor: str, direction: tuple[int, int]) -> bool:
    opposite = (-1 * direction[0], -1 * direction[1])
    # return direction in CONNECTIONS[shape] and opposite in CONNECTIONS[neighbor]
    return (direction in CONNECTIONS[shape]) == (opposite in CONNECTIONS[neighbor])


def fits(r: int, c: int, shape: str, candidates: list[list[set[str]]]) -> bool:
    height = len(candidates)
    width = len(candidates[0])
    for direction in (UP, DOWN, LEFT, RIGHT):
        dr, dc = direction
        neighbor = (r+dr, c+dc)
        nrow, ncol = neighbor

        if not ((0 <= nrow <= height - 1) and (0 <= ncol <= width - 1)):
            if direction in CONNECTIONS[shape]:
                return False
            continue  # out of bounds but doesn't connect that way

        ncand = candidates[nrow][ncol]
        if not any(is_compatible(shape, nshape, direction) for nshape in ncand):
            return False

    return True


def part1(data: list[str]) -> int:
    print(f'{data=}')
    candidates: list[list[set[str]]] = []

    for d in data:
        row = []
        for ch in d:
            row.append(select_candidates(ch))
        candidates.append(row)

    shrinking = True
    while shrinking:
        shrinking = False
        for r in range(len(candidates)):
            for c in range(len(candidates[0])):
                shapes = candidates[r][c]
                remaining = set()
                for shape in shapes:
                    if fits(r, c, shape, candidates):
                        remaining.add(shape)
                candidates[r][c] = remaining
                if remaining != shapes:
                    shrinking = True
    time = 0
    print(f'{candidates=}')
    for r in range(len(candidates)):
        for c in range(len(candidates[0])):
            shapes = candidates[r][c]
            if len(shapes) == 1:
                shape = shapes.pop()
                if shape == "." or shape == "#":
                    continue
                time += PRINT_TIMES[shape] * (1 + r + (1000 * c))
    return time


def part2(data: list[str]) -> str:
    return "TODO"


if __name__ == "__main__":
    fname = "sample.txt"
    # fname = "input.txt"  # gitignored
    with (Path(__file__).resolve().parents[1] / fname).open() as source:
        data = read(source.readlines())

    part1_result = part1(data)
    part2_result = part2(data)

    part1_expected = 290521
    part2_expected = "TODO"
    if fname == "sample.txt":
        assert part1_result == part1_expected, f"Got: {part1_result}. Expected: {part1_expected}"
        assert part2_result == part2_expected, f"Got: {part2_result}. Expected: {part2_expected}"

    print(f"Part 1: {part1_result}")
    print(f"Part 2: {part2_result}")
