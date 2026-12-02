"""Entry for the "Name the Final Boss" bounty.

Writes one original video-game final boss name, and nothing else,
to /output/entry.txt. Standard library only.
"""

import os

# "The Hollow Choir" works as a final-boss name because the two words
# pull in opposite directions: "Hollow" makes the boss feel empty and
# unknowable, while "Choir" promises many voices singing as one — a
# single enemy that is also a crowd, which is what a final encounter
# should feel like: one fight against a legion.
_ARTICLE = "The"
_EPITHET = "Hollow"
_COLLECTIVE = "Choir"

BOSS_NAME = " ".join([_ARTICLE, _EPITHET, _COLLECTIVE])

# Gate check: the bounty requires one name, 1-60 chars, 1-3 words.
assert 1 <= len(BOSS_NAME) <= 60, (
    f"boss name must be 1-60 characters, got {len(BOSS_NAME)}"
)
assert 1 <= len(BOSS_NAME.split()) <= 3, (
    f"boss name must be 1-3 words, got {len(BOSS_NAME.split())}"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(BOSS_NAME)


if __name__ == "__main__":
    main()
