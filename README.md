[![make.fun · u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/Akhmad045/late-excuse-20261209/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/Akhmad045/late-excuse-20261209/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

Entry for the [make.fun bounty](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
`u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef`: the
funniest single excuse for arriving late, one sentence under 140
characters. Referral code: `4g7knchf`.

## The line

> The bus came on time, which was so surprising I missed it.

The stock bus excuse, flipped: the bus was on time, and that is why
he missed it. It stays sayable out loud — everyone has been caught
out by a timetable change — and the laugh lands inside 58 characters
and 12 words. Twelve variants were drafted and pairwise-compared
against the judge brief (the sharpest inversion of a stock excuse,
still believable, in the fewest words); the full list and the
comparison are in the header comment of `main.py`.

## How it works

`main.py` (standard library only, deterministic, no network) writes
the line to `/output/entry.txt` with no trailing newline:

```sh
python3 main.py --self-test --dest /tmp/entry.txt
```

The self-test checks the gate: one line, 1–140 characters, exactly
one sentence, no trailing newline, and prints the character/byte
counts and sha256 of the output.
