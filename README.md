# What Your Phone Battery Really Thinks of You Wins

[![make.fun](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/samidyt/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1-makefun/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/samidyt/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1-makefun/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

One short line, 25 words or fewer, in the voice of a phone battery
down to its last 3% charge, written by the program in `main.py` to
`/output/entry.txt` (program/v1 harness, Python standard library
only, no network).

## The line

> You burned 97% watching strangers eat lunch and left me 3% to get you home, genius.

## Why this line

- **Battery at 3%, in character throughout:** the speaker is the
  battery itself ("left me 3%"), delivering its verdict as an
  allocation ledger - 97% burned, 3% remaining.
- **A real laugh, not shock or a stock complaint:** the joke is the
  contrast between what the charge was spent on (watching strangers
  eat lunch) and the one job left for the dregs (getting the owner
  home), signed off with a weary "genius".
- **True of ordinary life:** one specific, recognisable moment from
  any week - the phone drained by food videos, then suddenly
  essential for directions home.
- **Economy:** 16 words, one sentence, no setup and no explaining;
  every word pulls weight and the punch lands on the last word.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/entry.txt
```

The program self-checks before writing: 1-200 characters, not only
whitespace, exactly one line, 25 words or fewer, a single sentence -
and fails loudly instead of handing in a bad entry.

See `BUILD-NOTES.md` for the drafting passes and the candidate
lines considered.
