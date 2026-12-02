import heapq


def read(numlines: list[str]) -> list[int]:
    nums = []
    for n in numlines:
        inter = n.rstrip()
        if inter == '':
            continue
        nums.append(int(inter))
    return nums


def to_freq(data: list[int]) -> dict[int, int]:
    freq = dict()
    for d in data:
        if d not in freq:
            freq[d] = 1
        else:
            freq[d] += 1
    return freq


def build_heap(freq: dict[int, int], multiplier: int = 1, k: int = 3) -> list[(int, int)]:
    counts = []
    for key, val in freq.items():
        heapq.heappush(counts, (multiplier * val, key))
        if len(counts) > k:
            heapq.heappop(counts)
    return counts


def part1(data: str) -> str:
    freq = to_freq(data)

    # alternative
    # counts = heapq.nlargest(3, freq.items(), key=lambda pair: pair[1])
    counts = build_heap(freq, multiplier=1, k=3)

    result = 1
    while counts:
        result *= heapq.heappop(counts)[1]

    return result


def part2(data: str) -> str:
    freq = to_freq(data)

    # alternative
    # counts = heapq.nsmallest(3, freq.items(), key=lambda pair: pair[1])
    counts = build_heap(freq, multiplier=-1, k=3)

    result = 1
    while counts:
        result *= heapq.heappop(counts)[1]

    return result


if __name__ == "__main__":
    # the three most common IDs are 76, 57, and 43. Multiplying these IDs
    # together gives 186276
    fname = "sample.txt"
    # fname = "input.txt"  # gitignored
    with open(f"./2026/day1/{fname}") as f:
        data = read(f.readlines())

    part1_result = part1(data)
    part2_result = part2(data)

    part1_expected = 186276
    # part 2 is least common
    part2_expected = 193050

    if fname == "sample.txt":
        assert part1_result == part1_expected, f"Got: {part1_result}. Expected {part1_expected}"
        assert part2_result == part2_expected, f"Got: {part2_result}. Expected {part2_expected}"

    print(f"Part 1: {part1_result}")
    print(f"Part 2: {part2_result}")
