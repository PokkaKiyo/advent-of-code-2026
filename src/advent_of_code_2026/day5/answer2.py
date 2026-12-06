import re
import sys
from abc import ABC, abstractmethod

type ScreenDisplay = list[str]


class Operation(ABC):
    @abstractmethod
    def execute(self, x: ScreenDisplay) -> ScreenDisplay:
        raise NotImplementedError


class Append(Operation):
    def __init__(self, operand: str):
        self.operand = operand

    def execute(self, x: ScreenDisplay) -> ScreenDisplay:
        if len(x) == 1 and x[0] == "0":
            return [self.operand]
        elif len(x) == 4:
            return x
        else:
            return x + [self.operand]

    def __str__(self) -> str:
        return f"+{self.operand}"


class Multiply(Operation):
    def __init__(self, operand: str):
        self.operand = operand

    def execute(self, x: ScreenDisplay) -> ScreenDisplay:
        x_int = _liststr_to_int(x)
        x_int *= int(self.operand)
        if x_int >= 10_000:
            return x
        result = _int_to_liststr(x_int)
        return result

    def __str__(self) -> str:
        return f"*{self.operand}"


class Division(Operation):
    def __init__(self, operand: str):
        self.operand = operand

    def execute(self, x: ScreenDisplay) -> ScreenDisplay:
        x_int = _liststr_to_int(x)
        x_int = x_int // int(self.operand)
        result = _int_to_liststr(x_int)
        return result

    def __str__(self) -> str:
        return f"/{self.operand}"


class Replace(Operation):
    def __init__(self, from_: str, to_: str):
        self.from_ = from_
        self.to_ = to_

    def execute(self, x: ScreenDisplay) -> ScreenDisplay:
        result: ScreenDisplay = []
        for v in x:
            if v == self.from_:
                result.append(self.to_)
            else:
                result.append(v)
        return result

    def __str__(self) -> str:
        return f"{self.from_}->{self.to_}"


class Octal(Operation):
    def execute(self, x: ScreenDisplay) -> ScreenDisplay:
        x_int = _liststr_to_int(x)
        x_oct = oct(x_int)[2:]
        if len(x_oct) > 4:
            return x
        return [*x_oct]

    def __str__(self) -> str:
        return "oct"


class Backspace(Operation):
    def execute(self, x: ScreenDisplay) -> ScreenDisplay:
        if len(x) == 1:
            return ["0"]
        return x[:-1]

    def __str__(self) -> str:
        return "bksp"


# class Null(Operation):
#     def execute(self, x: ScreenDisplay) -> ScreenDisplay:
#         return x

#     def __str__(self) -> str:
#         return "null"


def _liststr_to_int(x: ScreenDisplay) -> int:
    return int("".join(x))


def _int_to_liststr(x: int) -> ScreenDisplay:
    return [*str(x)]


def get_operations(test_data: str) -> list[Operation]:
    ss = test_data.split()
    result = [_get_operation(s) for s in ss]
    # for s, o in zip(ss, result, strict=True):
    #     print(f"{s=}, {o}")
    return result


APPEND_REGEX = re.compile(r"\[(\d)\]")
MULTIPLY_REGEX = re.compile(r"\[\*(\d)\]")
DIVISION_REGEX = re.compile(r"\[/(\d)\]")
REPLACEMENT_REGEX = re.compile(r"\[(\d)\-\>(\d)\]")


def _get_operation(s: str):
    if s == "[oct]":
        return Octal()
    if s == "[bksp]":
        return Backspace()
    if matched := APPEND_REGEX.match(s):
        return Append(matched.group(1))
    if matched := MULTIPLY_REGEX.match(s):
        return Multiply(matched.group(1))
    if matched := DIVISION_REGEX.match(s):
        return Division(matched.group(1))
    if matched := REPLACEMENT_REGEX.match(s):
        return Replace(from_=matched.group(1), to_=matched.group(2))

    raise NotImplementedError(f"Cannot determine operator for {s!r}")


def permutate(operators: list[Operation]) -> int:
    seen: set[int] = set()
    pending: dict[int, ScreenDisplay] = {0: ["0"]}
    while pending:
        seen.update(pending)
        pending, pending_ = {}, pending
        for sd in pending_.values():
            for operator in operators:
                sd_ = operator.execute(sd)
                sd_int = _liststr_to_int(sd_)
                if sd_int in seen:
                    continue
                pending[sd_int] = sd_

    return sum(seen)


def main() -> int:
    test_data = "[4] [*9] [6] [/2] [1->9] [*7] [0->9] [oct] [bksp]"
    operators = get_operations(test_data)
    result = permutate(operators)
    print(result)  # 40365486

    return 0


if __name__ == "__main__":
    sys.exit(main())
