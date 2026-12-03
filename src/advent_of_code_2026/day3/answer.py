import sys

from advent_of_code_2026.utils import get_input


def is_tree(val: str) -> bool:
    return val == "#"


def main() -> int:
    raw_data = get_input(__file__)
    rows = raw_data.splitlines()
    length = len(rows)
    breadth = len(rows[0])
    result = 0
    for row_num, row_of_trees in enumerate(rows):
        if row_num == length - 1:
            break
        for col_num, value in enumerate(row_of_trees):
            if not is_tree(value):
                continue
            for top_right_col_num in range(col_num + 1, breadth):
                if not is_tree(row_of_trees[top_right_col_num]):
                    continue
                bottom_row: int = row_num + (top_right_col_num - col_num)
                if bottom_row >= length:
                    break
                if is_tree(rows[bottom_row][col_num]) and is_tree(
                    rows[bottom_row][top_right_col_num]
                ):
                    result += 1
    print(result)  # 411

    return 0


if __name__ == "__main__":
    sys.exit(main())
