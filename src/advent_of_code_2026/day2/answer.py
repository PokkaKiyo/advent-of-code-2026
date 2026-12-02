import sys
from collections import Counter
from pathlib import Path


def get_input() -> str:
    return (Path(__file__).parent / "input.txt").read_text().strip()


WAYPOINTS = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def get_distance(current: str, destination: str) -> int:
    dist = WAYPOINTS[destination] - WAYPOINTS[current]
    if dist <= 0:
        dist += 6
    return dist


def main() -> int:
    # part 1
    current = "r"
    distance = 0
    input_data = get_input()
    for i in input_data:
        distance += get_distance(current=current, destination=i)
        current = i
    print(distance)  # 3568

    # part 2
    greed = 0
    counter = Counter(input_data)
    current = "r"
    for waypoint in ["r", "v", "b", "g", "y", "o"]:
        count = counter.get(waypoint, 0)
        if count == 0:
            continue
        greed += get_distance(current=current, destination=waypoint) + ((count - 1) * 6)
        current = waypoint
    print(greed)  # 5845

    return 0


if __name__ == "__main__":
    sys.exit(main())
