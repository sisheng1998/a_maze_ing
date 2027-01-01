import sys
from mazegen import MazeGenerator


def main(config_file: str) -> None:
    try:
        MazeGenerator(config_file)
    except Exception as e:
        print(f"[Error] {e}")
        sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("[Usage] python3 a_maze_ing.py <config_file>")
        sys.exit(1)

    main(sys.argv[1])
