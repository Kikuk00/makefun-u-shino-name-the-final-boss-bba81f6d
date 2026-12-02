"""Entry for the "Name the Final Boss" bounty.

Writes one original video-game final boss name, and nothing else,
to /output/entry.txt. Standard library only.
"""

import os

BOSS_NAME = "The Hollow Choir"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(BOSS_NAME)


if __name__ == "__main__":
    main()
