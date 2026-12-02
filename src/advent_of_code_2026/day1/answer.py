import sys
from collections import Counter
from pathlib import Path


def get_input() -> str:
    return (Path(__file__).parent / "input.txt").read_text()


def main() -> int:
    counter = Counter(map(int, get_input().split()))
    l = [(k, v) for k, v in counter.items()]
    l.sort(key=lambda x: x[1])

    largest = 1
    for i in range(1, 4):
        largest *= l[-i][0]
    print(largest)

    smallest = 1
    for i in range(3):
        smallest *= l[i][0]
    print(smallest)

    return 0


if __name__ == "__main__":
    sys.exit(main())
