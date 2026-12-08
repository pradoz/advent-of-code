from typing import Callable
from pathlib import Path


def read(lines: list[str]) -> list[Callable[int, int]]:
    operations = []
    for line in lines[0].split():
        button = line[1:len(line)-1]
        # print(f'{button=}')
        if "->" in button:
            old = button[0]
            new = button[-1]
            operations.append(lambda x, a=old, b=new: int(str(x).replace(a, b)))
        elif "*" in button:
            num = button[-1]
            operations.append(lambda x, n=num: x * int(n))
        elif "/" in button:
            num = button[-1]
            operations.append(lambda x, n=num: x // int(n))
        elif button == "oct":
            operations.append(lambda x: int(oct(x)[2:]))
        elif button == "bksp":
            operations.append(lambda x: x // 10)
        else:
            num = button[0]
            operations.append(lambda x, n=num: 10 * x + int(n))
    return operations


def part1(data: list[str]) -> int:
    after_one = set()
    after_two = set()
    after_three = set()
    for func in data:
        after_one.add(func(0))

    for x in after_one:
        for func in data:
            after_two.add(func(x))

    for x in after_two:
        for func in data:
            after_three.add(func(x))
    return sum(after_three.union(after_two).union(after_one))


def part2(data: list[str]) -> str:
    reached = {0}
    curr = {0}
    next_values = set()

    while len(curr) > 0:
        next_values = set()
        for x in curr:
            for func in data:
                val = func(x)
                if val not in reached and val <= 9999:
                    next_values.add(val)
        reached = reached.union(next_values)
        curr = next_values

    return sum(reached)


if __name__ == "__main__":
    print(oct(9))
    fname = "sample.txt"
    fname = "input.txt"  # gitignored
    with (Path(__file__).resolve().parents[1] / fname).open() as source:
        data = read(source.readlines())

    part1_result = part1(data)
    part2_result = part2(data)

    part1_expected = 4268
    part2_expected = -1
    if fname == "sample.txt":
        assert part1_result == part1_expected, f"Got: {part1_result}. Expected: {part1_expected}"
        assert part2_result == part2_expected, f"Got: {part2_result}. Expected: {part2_expected}"

    print(f"Part 1: {part1_result}")
    print(f"Part 2: {part2_result}")
