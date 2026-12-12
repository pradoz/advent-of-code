from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Union


Number = Union[int, Fraction]
Equation = tuple[dict[str, Number], tuple[Number, Number]]


@dataclass
class Point:
    x: int
    y: int


@dataclass
class Offset:
    dx: int
    dy: int


@dataclass
class Data:
    is_at: dict[str, Point]
    betwixt: list[tuple[str, str, str]]
    from_rel: list[tuple[str, str, Offset]]


def read(lines: list[str]) -> Data:
    is_at = dict()
    betwixt = []
    from_rel = []

    for line in lines:
        line = line.strip().split()
        name = line[0]
        if "between" in line:
            p1 = line[3]
            p2 = line[5]
            betwixt.append((name, p1, p2))
        elif "from" in line:
            parts = line[2].split(",")
            other = line[-1]
            dx = int(parts[0])
            dy = int(parts[1])
            from_rel.append((name, other, Offset(dx, dy)))
        elif "is" in line and "at" in line:
            parts = line[-1].split(",")
            x = int(parts[0])
            y = int(parts[1])
            is_at[name] = Point(x, y)

    return Data(is_at, betwixt, from_rel)


def part1(data: Data) -> tuple[int, int]:
    known: dict[str, Point] = data.is_at.copy()

    while "SHOVEL" not in known:
        for name, other, offset in data.from_rel:
            if other in known:
                base = known[other]
                known[name] = Point(base.x + offset.dx, base.y + offset.dy)

        for name, p1, p2 in data.betwixt:
            if p1 in known and p2 in known:
                a = known[p1]
                b = known[p2]
                known[name] = Point((a.x + b.x) // 2, (a.y + b.y) // 2)

    shovel = known["SHOVEL"]
    return (shovel.x, shovel.y)


def part2(data: Data, target: str) -> tuple[int, int]:
    equations = []
    for key, val in data.is_at.items():
        coeffs = {key: 1}
        rhs = (val.x, val.y)
        equations.append((coeffs, rhs))

    for name, other, offset in data.from_rel:
        # name='C' other='D' offset=Offset(dx=-91, dy=60)
        # C.x - D.x = -91
        # C.y - D.y = 60
        coeffs = {name: 1, other: -1}
        rhs = (offset.dx, offset.dy)
        equations.append((coeffs, rhs))

    for name, p1, p2 in data.betwixt:
        # name='SHOVEL' p1='F' p2='C'
        # 2 * SHOVEL = F + C => 2*SHOVEL - F - C = 0
        coeffs = {name: 2, p1: -1, p2: -1}
        rhs = (0, 0)
        equations.append((coeffs, rhs))

    variables = set()
    for coeffs, _ in equations:
        variables.update(coeffs)

    variables = sorted(variables - {target}) + [target]

    pivots = dict()
    for eq in equations:
        for var in variables:
            coeffs = eq[0]
            if var not in coeffs:
                continue

            if var in pivots:
                eq = eliminate_eq(eq, pivots[var], var)
            else:
                pivots[var] = eq
                break
    coeffs, rhs = pivots[target]
    factor = coeffs[target]
    x = int(rhs[0] / factor)
    y = int(rhs[1] / factor)

    return (x, y)


def eliminate_eq(left: Equation, right: Equation, var: str) -> Equation:
    factor = Fraction(-left[0][var], right[0][var])
    return add_equations(left, scale_equation(right, factor))


def scale_equation(eq: Equation, factor: Number) -> Equation:
    coeffs, rhs = eq
    return (
        {k: v*factor for k, v in coeffs.items() if v != 0},
        (rhs[0] * factor, rhs[1]*factor)
    )


def add_equations(left: Equation, right: Equation) -> Equation:
    lcoeffs, lrhs = left
    rcoeffs, rrhs = right
    combined_coeffs = {k: v for k, v in lcoeffs.items() if v != 0}
    combined_rhs = (lrhs[0] + rrhs[0], lrhs[1] + rrhs[1])

    for k, v in rcoeffs.items():
        if v == 0:
            continue
        if k in combined_coeffs:
            combined_coeffs[k] += v
            if combined_coeffs[k] == 0:
                del combined_coeffs[k]
        else:
            combined_coeffs[k] = v

    return (combined_coeffs, combined_rhs)


if __name__ == "__main__":
    fname = "sample.txt"
    # fname = "input.txt"  # gitignored
    with (Path(__file__).resolve().parents[1] / fname).open() as source:
        data = read(source.readlines())

    part1_result = part1(data)
    part2_result = part2(data, "SHOVEL" if fname == "sample.txt" else "X")

    part1_expected = (10185, 13797)
    part2_expected = (10185, 13797)
    if fname == "sample.txt":
        assert part1_result == part1_expected, f"Got: {part1_result}. Expected: {part1_expected}"
        assert part2_result == part2_expected, f"Got: {part2_result}. Expected: {part2_expected}"

    print(f"Part 1: {part1_result}")
    print(f"Part 2: {part2_result}")
