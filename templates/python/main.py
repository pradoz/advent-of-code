from pathlib import Path


def read(lines: list[str]) -> list[str]:
    # TODO: parse the input for this puzzle.
    return lines


def part1(data: list[str]) -> str:
    # TODO: implement part 1.
    return "TODO"


def part2(data: list[str]) -> str:
    # TODO: implement part 2.
    return "TODO"


if __name__ == "__main__":
    fname = "sample.txt"
    # fname = "input.txt"  # gitignored
    with (Path(__file__).resolve().parents[1] / fname).open() as source:
        data = read(source.readlines())

    part1_result = part1(data)
    part2_result = part2(data)

    part1_expected = "TODO"
    part2_expected = "TODO"
    if fname == "sample.txt":
        assert part1_result == part1_expected, f"Got: {part1_result}. Expected: {part1_expected}"
        assert part2_result == part2_expected, f"Got: {part2_result}. Expected: {part2_expected}"

    print(f"Part 1: {part1_result}")
    print(f"Part 2: {part2_result}")
