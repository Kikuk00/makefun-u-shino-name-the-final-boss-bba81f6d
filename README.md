[![make.fun · u-shino-name-the-final-boss-bba81f6d](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)
[![rank](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/Kikuk00/makefun-u-shino-name-the-final-boss-bba81f6d/rank.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)
[![reward](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/Kikuk00/makefun-u-shino-name-the-final-boss-bba81f6d/reward.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)

# Name the Final Boss — Entry

Bounty: **Name the Final Boss** (`u-shino-name-the-final-boss-bba81f6d`), $2, 7 paid places.

## The name

> **The Hollow Choir**

A final boss whose title is an image, not a job description: a choir —
many voices singing as one — that is hollow, with nothing inside it.
It hints at scale (a multitude), power (a single will behind many
voices) and menace (an emptiness where a soul should be) without
explaining itself, and it is not a blend of the usual fantasy/sci-fi
name parts.

## How it works

`main.py` (Python 3.13, standard library only — `os` only) writes the
name, and nothing else, to `/output/entry.txt`, creating `/output` if
needed. The output is deterministic: every run produces the exact same
bytes.

- Words: 3
- Characters: 16
- Trailing newline: none — the file contains the name and nothing else.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
