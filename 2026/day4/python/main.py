from pathlib import Path


def read(lines: list[str]) -> list[str]:
    barcodes = []
    for line in lines:
        barcodes.append(line.strip())
    return barcodes


def can_repeate(barcode: str, length: int) -> bool:
    for slot in range(length):
        group = barcode[slot::length]
        known = {color for color in group if color != "?"}
        if len(known) > 1:
            return False
    return True


def find_shortest_prog(barcode: str) -> int:
    # shortest = float('inf')
    shortest = 0

    for length in range(1, len(barcode)+1):
        if can_repeate(barcode, length):
            # if length < shortest:
            #     shortest = length
            shortest = length  # first one is the shortest
            break

    return shortest


def part1(barcodes: list[str]) -> int:
    count = 0
    for bc in barcodes:
        count += find_shortest_prog(bc)
    return count


def part2(barcodes: list[str]) -> int:
    concat_barcode = "".join(barcodes)
    return find_shortest_prog(concat_barcode)


if __name__ == "__main__":
    fname = "sample.txt"
    # fname = "input.txt"  # gitignored
    inp = 'abcabc'
    expected = 3
    got = find_shortest_prog(inp)
    assert got == expected, f"{got=} {expected=}"
    assert can_repeate("??b?????", 1) is True
    assert can_repeate("???", 1) is True
    assert can_repeate("rrv", 2) is False

    with (Path(__file__).resolve().parents[1] / fname).open() as source:
        data = read(source.readlines())

    part1_result = part1(data)
    part2_result = part2(data)

    part1_expected = 16
    part2_expected = 29
    if fname == "sample.txt":
        assert part1_result == part1_expected, f"Got: {part1_result}. Expected: {part1_expected}"
        assert part2_result == part2_expected, f"Got: {part2_result}. Expected: {part2_expected}"

    print(f"Part 1: {part1_result}")
    print(f"Part 2: {part2_result}")
