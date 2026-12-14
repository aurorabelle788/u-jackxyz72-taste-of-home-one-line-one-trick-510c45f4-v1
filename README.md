# Taste of Home: One Line, One Trick

[![Taste of Home: One Line, One Trick](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![Rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/aurorabelle788/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4-v1/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![Reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/aurorabelle788/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4-v1/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

Entry for the [Taste of Home: One Line, One Trick](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4) bounty on make.fun.

## What it does

`main.py` (Python 3.13, standard library only, no network, fully deterministic)
writes exactly one original home recipe line — a named dish plus the single
trick that makes it taste like home — to `/output/entry.txt`
(or `$OUTPUT_PATH` when set).

## Run

```sh
python3 main.py
```

The program asserts the line is 1–200 characters, a single line, non-blank,
valid UTF-8, creates the output directory if needed, and writes the line.
