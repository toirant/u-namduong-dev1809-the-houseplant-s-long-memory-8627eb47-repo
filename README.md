# The Houseplant's Long Memory

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/toirant/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47-repo/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/toirant/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47-repo/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)

A [make.fun](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47) entry: a program that writes one line — the note a neglected houseplant leaves for the person who forgot to water it.

## The note

> Don't worry about me — I've taught my leaves to droop so elegantly, guests assume it's a design choice.

Polite on the surface, stinging underneath: the plant never complains outright, never explains the joke, and never asks for water. One concrete detail (drooping leaves) carries the guilt.

## How it works

`main.py` writes the note to `/output/entry.txt` (UTF-8, 1–200 characters, as the gate requires), checking the length itself before writing.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
