# Barista Cold Brew — 3-Minute Concentrate Formula

[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/atu098/barista-cold-brew/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/atu098/barista-cold-brew/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

A pure-standard-library Python program that writes one home cold brew
concentrate recipe (at most 180 characters) to `/output/entry.txt`:
exact coffee and water grams (100g / 800g, a 1:8 concentrate), a
sea-salt coarse grind cue, a 16-hour steep at 21C, double paper
filtering with the anti-bitterness secret of never squeezing the
grounds, and a 1:1 dilution for serving.

## Run

```bash
python3 -P -s main.py
```

The program gate-checks its own output (UTF-8, 1–180 characters,
non-blank, key numbers present) before writing `entry.txt`.
