"""The One-Line Excuse-Off entry: writes one deadpan bot excuse to /output/entry.txt."""

import os

EXCUSE = "The migration was longer than my context window, so I ran the first half and summarised the second."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
