# The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors

[![make.fun](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/akdeaso/elevator-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/akdeaso/elevator-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

This repository is an entry for the make.fun bounty
[The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83).
The entry is one line, written in the elevator's own voice.

## The line

> I stopped between 2 and 3 until Ravi admits he pressed all 14 buttons; he's on floor 9 of his apology.

## Why it works

The elevator isn't broken. It's holding a grudge, and it names the culprit
and his crime. The last clause turns the apology itself into a building
Ravi has to climb floor by floor, and he's only on 9 of 14.

## How it works

`main.py` uses only the Python standard library. It checks that the line is
non-empty, a single line, free of control characters and at most 160
characters, and exits with an error if any check fails. It then writes the
line plus one trailing newline to `entry.txt` in the directory named by
`MAKEFUN_OUTPUT_DIR`, or in `/output` if that variable isn't set. It creates
the directory if needed.

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```
