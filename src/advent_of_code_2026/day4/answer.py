import sys
from itertools import batched

from advent_of_code_2026.utils import get_input


def can_fit(candidate: list[str], value: str) -> bool:
    for idx, ch in enumerate(value):
        if ch == "?":
            continue
        cand = candidate[idx]
        if cand == "?" or cand == ch:
            candidate[idx] = ch
            continue
        else:
            return False

    return True


def is_valid(data: str, size: int) -> bool:
    if size >= len(data):
        return True
    candidate = ["?"] * size

    batches = batched(data, n=size)
    for batch in batches:
        substring = "".join(batch)
        if not can_fit(candidate, substring):
            return False

    print(f"Candidate = {candidate}")
    return True


def main() -> int:
    data = get_input(__file__)
    result = 0
    for _line_number, line in enumerate(data.splitlines()):
        for size in range(1, len(line) + 1):
            if is_valid(line, size):
                print(f"{_line_number}: {line}, {size}")
                result += size
                break
    print("Result =", result)

    return 0


if __name__ == "__main__":
    sys.exit(main())
