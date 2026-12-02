from pathlib import Path


TRACK = "roygbv"


'''
i
o   b   b   v   b

0   1   2   3   4   5
r   o   y   g   b   v

0   1   2   3   4   5   6   7   8   9   10  11  12  13  14  15  16  17
r   o   y   g   b   v   r   o   y   g   b   v   r   o   y   g   b   v
j0  j1          j2                      j3  j4                  j5
'''


def read(lines: list[str]) -> str:
    return lines[0].strip()


def advance(curr_waypoint: str, next_waypoint: str) -> int:
    curr_pos = TRACK.find(curr_waypoint)
    next_pos = TRACK.find(next_waypoint)
    if next_pos > curr_pos:
        return next_pos - curr_pos
    else:
        return len(TRACK) - curr_pos + next_pos


def part1(data: str) -> int:
    curr_waypoint = TRACK[0]
    distance = 0

    for next_waypoint in data:
        distance += advance(curr_waypoint, next_waypoint)
        curr_waypoint = next_waypoint

    return distance


def to_freq(data: str) -> dict[str, int]:
    freq = dict()
    for d in data:
        if d not in freq:
            freq[d] = 1
        else:
            freq[d] += 1
    return freq


def next_furthest(curr_waypoint: str, freq: dict[str, int]) -> int:
    furthest = 0
    next_waypoint = None

    for color, count in freq.items():
        if count == 0:
            continue
        distance = advance(curr_waypoint, color)
        if distance > furthest:
            furthest = distance
            next_waypoint = color
    return next_waypoint


def part2(data: str) -> int:
    curr_waypoint = TRACK[0]
    distance = 0
    freq = to_freq(data)

    for _ in range(len(data)):
        next_waypoint = next_furthest(curr_waypoint, freq)
        freq[next_waypoint] -= 1
        distance += advance(curr_waypoint, next_waypoint)
        curr_waypoint = next_waypoint

    return distance


if __name__ == "__main__":
    fname = "sample.txt"
    # fname = "input.txt"  # gitignored
    with (Path(__file__).resolve().parents[1] / fname).open() as source:
        data = read(source.readlines())

    part1_result = part1(data)
    part2_result = part2(data)

    part1_expected = 16
    part2_expected = 32
    if fname == "sample.txt":
        assert part1_result == part1_expected, f"Got: {part1_result}. Expected: {part1_expected}"
        assert part2_result == part2_expected, f"Got: {part2_result}. Expected: {part2_expected}"

    print(f"Part 1: {part1_result}")
    print(f"Part 2: {part2_result}")
