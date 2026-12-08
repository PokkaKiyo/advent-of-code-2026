import re
import sys
from dataclasses import dataclass
from typing import assert_never

from advent_of_code_2026.utils import get_input


@dataclass
class IsAt:
    x: int
    y: int


@dataclass
class IsFrom:
    a: str
    x: int
    y: int


@dataclass
class IsBetween:
    a: str
    b: str


type Instruction = IsAt | IsFrom | IsBetween
IsAtPattern = re.compile(r"([A-Z]+) is at (\d+,\d+)")
match_ = IsAtPattern.match("B is at 12802,18167")
assert match_
assert match_.group(1) == "B"
assert match_.group(2) == "12802,18167"

IsFromPattern = re.compile(r"([A-Z]+) is ([+-]+\d+,[+-]+\d+) from ([A-Z]+)")
match_ = IsFromPattern.match("TGWJ is -285,+177 from PKC")
assert match_
assert match_.group(1) == "TGWJ"
assert match_.group(2) == "-285,+177"
assert match_.group(3) == "PKC"

IsBetweenPattern = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")
match_ = IsBetweenPattern.match("CHN is between GT and TSWT")
assert match_
assert match_.group(1) == "CHN"
assert match_.group(2) == "GT"
assert match_.group(3) == "TSWT"


def parse_instructions(data: str) -> dict[str, Instruction]:
    result: dict[str, Instruction] = {}
    for line in data.splitlines():
        if match_ := IsAtPattern.match(line):
            base = match_.group(1)
            x, _, y = match_.group(2).partition(",")
            result[base] = IsAt(x=int(x), y=int(y))
        elif match_ := IsFromPattern.match(line):
            base = match_.group(1)
            x, _, y = match_.group(2).partition(",")
            result[base] = IsFrom(x=int(x), y=int(y), a=match_.group(3))
        elif match_ := IsBetweenPattern.match(line):
            base = match_.group(1)
            result[base] = IsBetween(a=match_.group(2), b=match_.group(3))
        else:
            assert False, line
    return result


def main() -> int:
    instructions = parse_instructions(get_input(__file__))

    unsolved: set[str] = {"SHOVEL"}
    solution: dict[str, Instruction] = {}
    while unsolved:
        unsolved, solving = set(), unsolved
        for s in solving:
            instruction = instructions[s]
            solution[s] = instruction
            match instruction:
                case IsBetween():
                    if instruction.a not in solution:
                        unsolved.add(instruction.a)
                    if instruction.b not in solution:
                        unsolved.add(instruction.b)
                case IsFrom():
                    if instruction.a not in solution:
                        unsolved.add(instruction.a)
                case IsAt():
                    pass
                case _:
                    assert_never(instruction)

    resolved: dict[str, tuple[int, int]] = {}
    for name, instruction in reversed(solution.items()):
        match instruction:
            case IsAt():
                resolved[name] = instruction.x, instruction.y
            case IsFrom():
                relative = resolved[instruction.a]
                resolved[name] = (
                    relative[0] + instruction.x,
                    relative[1] + instruction.y,
                )
            case IsBetween():
                relative1 = resolved[instruction.a]
                relative2 = resolved[instruction.b]
                resolved[name] = (
                    ((relative1[0] + relative2[0]) // 2),
                    ((relative1[1] + relative2[1]) // 2),
                )
            case _:
                assert_never(instruction)

    print(",".join(map(str, resolved["SHOVEL"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
