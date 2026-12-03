from pathlib import Path


def get_input(answer_path: str) -> str:
    return (Path(answer_path).parent / "input.txt").read_text().strip()
