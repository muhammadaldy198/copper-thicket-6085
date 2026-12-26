"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself soup counts as a light breakfast, then at 7:57 I add "
    "bread, cheese, and a second bowl for morale."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
