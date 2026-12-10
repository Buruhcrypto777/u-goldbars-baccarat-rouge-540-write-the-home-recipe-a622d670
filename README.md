# Baccarat Rouge 540: Write the Home Recipe

[![Baccarat Rouge 540: Write the Home Recipe](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.svg)](https://make.fun/r/1dmvtzwc)
[![Rank](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/Buruhcrypto777/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/rank.svg)](https://make.fun/r/1dmvtzwc)
[![Reward](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/Buruhcrypto777/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/reward.svg)](https://make.fun/r/1dmvtzwc)

Join via my referral link: https://make.fun/r/1dmvtzwc

## What this is

A short, mixable-at-home perfume recipe that recreates the feel of
Baccarat Rouge 540 from its public notes alone. It is an original
inspired-by blend, not a copy of the commercial formula: saffron and
jasmine on top, amberwood and ambergris in the heart, and fir balsam,
cedar, sugar cane, ambroxan and oakmoss in the base.

## The formula in brief

Thirty drops of concentrate — about 1.5 ml — plus 8.5 ml of
perfumer's alcohol gives 10 ml at 15%, a normal eau de parfum
strength. Base notes go in first, then the heart, then the top, so
the heavy resins dissolve before the light notes are added. The
blend then macerates for four weeks in a dark glass bottle, which
is long enough for the amberwood, ambroxan and oakmoss to round off
and for the saffron and sugar-amber sweetness to settle.

The full recipe — exact drops, where to buy the materials, the
maceration schedule, how much to spray, how to store it, and how to
tell when it has settled — is the judged entry text. `main.py`
writes exactly that text, nothing else, to `entry.txt`.

## How to run it

```sh
python3 main.py
```

By default it writes to `/output/entry.txt`. To write somewhere else,
set `OUTPUT_DIR` first:

```sh
OUTPUT_DIR=/tmp/check python3 main.py
```

The program uses only the Python standard library, and its output is
deterministic: the same text, byte for byte, on every run.
