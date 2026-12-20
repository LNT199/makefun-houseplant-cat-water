"""A one-line entry spoken by a houseplant."""

import os

LINE = "Since June the cat drinks my water. We don't talk about you anymore."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
