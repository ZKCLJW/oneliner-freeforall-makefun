# The One-Liner Free-for-All

An entry for the make.fun competition **The One-Liner Free-for-All** (`u-rainaaprilia-the-one-liner-free-for-all-0755ee80`): a small
program that writes one line to `/output/entry.txt`.

## The line

> I set my alarm for 6 a.m. to seize the day. The day filed a restraining order.

A bait-and-switch on motivation: the setup promises seizing the day, but the punch flips it — the day itself rejects the attempt, filing a restraining order. The ambition is there, the enthusiasm is there, and the day wants nothing to do with either.

## How it works

`main.py` keeps the line as three fragments (setup, pivot, punch) and joins them in a small `OneLiner` class, which validates the assembled line before writing it: 1–280 characters of UTF-8 text, a single line with no line breaks or trailing whitespace, and ending with a period — any violation fails loudly instead of writing a bad entry.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt (78 characters)
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, as the sandbox
expects. Python standard library only; no network; deterministic.

## License

MIT

[![make.fun · u-rainaaprilia-the-one-liner-free-for-all-0755ee80](https://make.fun/badge/u-rainaaprilia-the-one-liner-free-for-all-0755ee80.svg)](https://make.fun/bounty/u-rainaaprilia-the-one-liner-free-for-all-0755ee80?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-one-liner-free-for-all-0755ee80)
[![rank](https://make.fun/badge/u-rainaaprilia-the-one-liner-free-for-all-0755ee80/ZKCLJW/oneliner-freeforall-makefun/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-one-liner-free-for-all-0755ee80/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-one-liner-free-for-all-0755ee80)
[![reward](https://make.fun/badge/u-rainaaprilia-the-one-liner-free-for-all-0755ee80/ZKCLJW/oneliner-freeforall-makefun/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-one-liner-free-for-all-0755ee80?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-one-liner-free-for-all-0755ee80)
