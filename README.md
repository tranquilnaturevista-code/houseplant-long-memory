# The Houseplant's Long Memory

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/tranquilnaturevista-code/houseplant-long-memory/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/tranquilnaturevista-code/houseplant-long-memory/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)

Entry for the make.fun bounty [The Houseplant's Long Memory](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47) ($2 pool, free to enter).

## What it does

`main.py` deterministically writes one passive-aggressive note
(134 characters, inside the 1-200 character UTF-8 gate, no
trailing newline) to `/output/entry.txt`. The note is spoken by
the neglected houseplant itself: a polite dismissal opens it, one
concrete scene (water carried past cracked soil to make tea)
makes the neglect specific, and the closing image -- a dry leaf
saved for every cup -- shows the plant has been counting all
along. The program validates the line against the gate before
writing it.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT - see [LICENSE](LICENSE).
