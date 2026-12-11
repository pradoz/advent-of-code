from dataclasses import dataclass
from pathlib import Path


@dataclass
class Data:
    seed: str
    pw_start: int
    pw_length: int


def read(lines: list[str]) -> Data:
    def _read_part(idx: int, part_num: int = -1):
        return lines[idx].split()[part_num]

    return Data(
        seed=_read_part(0),
        pw_start=int(_read_part(1)),
        pw_length=int(_read_part(2)),
    )


def part1(data: Data) -> str:
    step = 1
    result = [x for x in data.seed]

    while len(result) < data.pw_start + data.pw_length - 1:
        curr = result[step-1:2*step-1]
        for c in reversed(curr):
            result.append(c)
        step += 1
    return "".join(result[data.pw_start - 1:data.pw_start + data.pw_length - 1])


def compute_src_index(index: int, step: int, prev_len: int) -> int:
    return (2*step - 2) - (index - prev_len)


def find_step(index: int, length: int) -> tuple[int, int]:
    step = 0
    while index >= length:
        step += 1
        length += step
    return (step, length - step)


def char_at(seed: str, index: int) -> str:
    while index > len(seed) - 1:
        step, prev_len = find_step(index, len(seed))
        index = compute_src_index(index, step, prev_len)
    return seed[index]


def part2(data: Data) -> str:
    index = 10 ** 14 + data.pw_start - 1
    result = []
    for i in range(index, index + data.pw_length):
        c = char_at(data.seed, i)
        result.append(c)
    return "".join(result)


if __name__ == "__main__":
    fname = "sample.txt"
    # fname = "input.txt"  # gitignored
    with (Path(__file__).resolve().parents[1] / fname).open() as source:
        data = read(source.readlines())

    part1_result = part1(data)

    assert compute_src_index(13, 4, 11) == 4
    assert compute_src_index(23, 6, 20) == 7
    assert find_step(13, 5) == (4, 11)
    assert find_step(23, 5) == (6, 20)
    part2_result = part2(data)

    part1_expected = "dceacbed"
    part2_expected = "edebcaac"
    if fname == "sample.txt":
        assert part1_result == part1_expected, f"Got: {part1_result}. Expected: {part1_expected}"
        assert part2_result == part2_expected, f"Got: {part2_result}. Expected: {part2_expected}"

    print(f"Part 1: {part1_result}")
    print(f"Part 2: {part2_result}")
